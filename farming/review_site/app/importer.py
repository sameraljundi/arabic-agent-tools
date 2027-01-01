"""Import Q&A entries from JSONL, mapping field names leniently (v1 and v2 files)."""
import hashlib
import json
from dataclasses import dataclass, field

from sqlalchemy.orm import Session

from .models import Entry, now

# First matching key wins. Keys are compared case-insensitively.
ALIASES = {
    "id": ["id", "qid", "uid", "entry_id", "question_id", "_id"],
    "topic": ["topic", "category", "subject", "domain", "crop", "tag", "tags"],
    "region": ["region", "governorate", "area", "location", "province"],
    "audience": ["audience", "target_audience", "user_type", "persona"],
    "question": [
        "question_syrian_dialect", "question_dialect", "question_levantine",
        "question_ar", "question_arabic", "question", "q", "prompt", "instruction", "input",
    ],
    "answer": [
        "answer_msa", "answer_ar", "answer_arabic", "answer", "a", "response", "output", "completion",
    ],
    "sources": [
        "source_urls", "source_url", "sources", "source", "references", "refs", "citations", "urls", "url",
    ],
    "safety_critical": ["safety_critical", "safety", "is_safety_critical", "critical", "high_risk"],
    "time_sensitive": ["time_sensitive", "is_time_sensitive", "seasonal", "perishable"],
    "as_of": ["as_of", "asof", "date", "updated", "last_updated", "verified_on"],
    "confidence": ["confidence", "confidence_level", "certainty", "score"],
}

TRUE_WORDS = {"1", "true", "yes", "y", "t", "نعم", "صح", "high", "critical"}


def extra_fields(raw_json: str) -> dict:
    """Fields in the original record that aren't mapped above (e.g. source_note), for display."""
    try:
        record = json.loads(raw_json or "{}")
    except json.JSONDecodeError:
        return {}
    from .items import HANDLED_KEYS

    known = {k for keys in ALIASES.values() for k in keys} | HANDLED_KEYS
    return {k: v for k, v in record.items() if str(k).lower().strip() not in known and v not in (None, "", [], {})}


def _pick(record: dict, name: str):
    lowered = {str(k).lower().strip(): v for k, v in record.items()}
    for key in ALIASES[name]:
        if key in lowered and lowered[key] not in (None, ""):
            return lowered[key]
    return None


def _to_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    if isinstance(value, (int, float)):
        return value != 0
    return str(value).strip().lower() in TRUE_WORDS


def _to_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        return ", ".join(str(v) for v in value)
    return str(value).strip()


def _to_sources(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        parts = [p.strip() for p in value.replace("\n", " ").replace(";", " ").replace(",", " ").split(" ")]
        return [p for p in parts if p]
    if isinstance(value, dict):
        return [str(v) for v in value.values() if v]
    if isinstance(value, (list, tuple)):
        out = []
        for item in value:
            if isinstance(item, dict):
                url = item.get("url") or item.get("href") or item.get("link") or item.get("title")
                if url:
                    out.append(str(url))
            elif item:
                out.append(str(item))
        return out
    return [str(value)]


def _same_json(text: str):
    try:
        return json.loads(text or "{}")
    except json.JSONDecodeError:
        return text


def content_hash(question: str, answer: str) -> str:
    return hashlib.sha256((question.strip() + "\n\u241e\n" + answer.strip()).encode("utf-8")).hexdigest()


def normalize(record: dict) -> dict:
    question = _to_text(_pick(record, "question"))
    answer = _to_text(_pick(record, "answer"))
    entry_id = _to_text(_pick(record, "id"))
    if not entry_id:
        entry_id = "q-" + hashlib.sha256(question.encode("utf-8")).hexdigest()[:12]
    return {
        "id": entry_id[:120],
        "topic": _to_text(_pick(record, "topic"))[:200],
        "region": _to_text(_pick(record, "region"))[:200],
        "audience": _to_text(_pick(record, "audience"))[:200],
        "question": question,
        "answer": answer,
        "sources": _to_sources(_pick(record, "sources")),
        "safety_critical": _to_bool(_pick(record, "safety_critical")),
        "time_sensitive": _to_bool(_pick(record, "time_sensitive")),
        "as_of": _to_text(_pick(record, "as_of"))[:40],
        "confidence": _to_text(_pick(record, "confidence"))[:40],
    }


@dataclass
class ImportResult:
    created: int = 0
    updated: int = 0
    unchanged: int = 0
    skipped: int = 0
    errors: list[str] = field(default_factory=list)

    def summary(self) -> str:
        return (f"created={self.created} updated={self.updated} unchanged={self.unchanged} "
                f"skipped={self.skipped} errors={len(self.errors)}")


def import_lines(db: Session, lines, source_file: str = "") -> ImportResult:
    """Upsert entries by id. A changed question/answer gets a new content hash, so earlier
    reviews are kept but no longer count toward approval (they show as 'on an older version')."""
    result = ImportResult()
    for lineno, line in enumerate(lines, start=1):
        if isinstance(line, bytes):
            line = line.decode("utf-8-sig")
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            record = json.loads(line)
            if not isinstance(record, dict):
                raise ValueError("line is not a JSON object")
        except (json.JSONDecodeError, ValueError) as exc:
            result.errors.append(f"line {lineno}: {exc}")
            continue
        data = normalize(record)
        if not data["question"] or not data["answer"]:
            result.skipped += 1
            result.errors.append(f"line {lineno}: missing question or answer")
            continue
        chash = content_hash(data["question"], data["answer"])
        fields = dict(
            topic=data["topic"], region=data["region"], audience=data["audience"],
            question=data["question"], answer=data["answer"],
            sources_json=json.dumps(data["sources"], ensure_ascii=False),
            safety_critical=data["safety_critical"], time_sensitive=data["time_sensitive"],
            as_of=data["as_of"], confidence=data["confidence"], content_hash=chash,
            raw_json=json.dumps(record, ensure_ascii=False), source_file=source_file[:300],
        )
        entry = db.get(Entry, data["id"])
        if entry is None:
            db.add(Entry(id=data["id"], **fields))
            result.created += 1
        else:
            changed = any(getattr(entry, k) != v for k, v in fields.items() if k not in ("raw_json", "source_file"))
            # A new dataset version can add images, knowledge items or reference links without
            # touching the question or answer. Keep the record current, but the content hash (and so
            # the answer reviews) stays as it is.
            record_changed = _same_json(entry.raw_json) != _same_json(fields["raw_json"])
            if changed or record_changed:
                for k, v in fields.items():
                    setattr(entry, k, v)
                entry.updated_at = now()
                result.updated += 1
            else:
                result.unchanged += 1
        db.flush()
    db.commit()
    return result
