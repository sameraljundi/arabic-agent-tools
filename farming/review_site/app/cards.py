"""Crop cards: import, read helpers and per-fact / per-image review status."""
import hashlib
import json
from dataclasses import dataclass, field

from sqlalchemy import select
from sqlalchemy.orm import Session

from .items import ITEM_VERDICTS, ItemStatus, _safe_url, _text, images_of
from .models import CardItemReview, CropCard, now

CARD_ITEM_TYPES = ("fact", "image")
SECTION_LABELS_AR = {
    "where": "أين يُزرع", "soil_water": "التربة والماء", "varieties": "الأصناف", "planting_time": "موعد الزراعة",
    "planting_how": "طريقة الزراعة", "propagation": "الإكثار", "spacing_pit": "المسافات والحفر",
    "young_tree_care": "رعاية الأشجار الصغيرة", "years_to_bearing": "سنوات حتى الإثمار",
    "drought_tolerance": "تحمل الجفاف", "water_fertiliser": "الري والتسميد", "pests_diseases": "الآفات والأمراض",
    "harvest": "الحصاد", "storage": "التخزين", "local_knowledge": "خبرة محلية",
}
CARD_SOURCE_TYPE_LABELS_AR = {
    "syria_official": "جهة رسمية سورية", "syria_research": "بحث سوري", "syria_news": "خبر سوري",
    "intl_org": "منظمة دولية", "neighbour_country": "بلد مجاور", "general_guide": "دليل عام",
    "local_farmer_knowledge": "خبرة مزارعين محلية",
}
CONF_LABELS_AR = {"high": "ثقة عالية", "medium": "ثقة متوسطة", "low": "ثقة منخفضة"}


def card_record(card: CropCard) -> dict:
    try:
        rec = json.loads(card.raw_json or "{}")
    except json.JSONDecodeError:
        return {}
    return rec if isinstance(rec, dict) else {}


def fact_id(section: str, text: str) -> str:
    return f"{section}-{hashlib.sha256(text.strip().encode('utf-8')).hexdigest()[:10]}"


def facts_of(rec: dict) -> list[dict]:
    """Flat list of facts in section order."""
    sources = {s.get("id"): s for s in rec.get("sources") or [] if isinstance(s, dict)}
    out = []
    sections = rec.get("sections") if isinstance(rec.get("sections"), dict) else {}
    for section, facts in sections.items():
        for f in facts or []:
            if isinstance(f, str):
                f = {"t": f}
            if not isinstance(f, dict) or not _text(f.get("t")):
                continue
            text = _text(f.get("t"), 5000)
            stypes = [str(x) for x in (f.get("source_types") or []) if x]
            out.append({
                "id": fact_id(section, text), "section": section,
                "section_label": SECTION_LABELS_AR.get(section, section), "text": text,
                "source_types": stypes, "conf": _text(f.get("conf"), 20), "review": bool(f.get("review")),
                "sources": [{"id": s, "title": _text(sources.get(s, {}).get("title") or s, 300),
                             "url": _safe_url(sources.get(s, {}).get("url"))} for s in (f.get("src") or [])],
            })
    return out


def source_types_of_card(rec: dict) -> set[str]:
    return {t for f in facts_of(rec) for t in f["source_types"]}


def card_summary(card: CropCard) -> dict:
    rec = card_record(card)
    facts = facts_of(rec)
    return {"id": card.id, "crop_ar": card.crop_ar, "crop_en": card.crop_en, "category": card.category,
            "facts": len(facts), "flagged": sum(f["review"] for f in facts), "images": len(images_of(rec)),
            "source_types": sorted(source_types_of_card(rec)), "needs_reviewer_check": bool(rec.get("needs_reviewer_check")),
            "status": _text(rec.get("status"), 60), "related_qa_ids": list(rec.get("related_qa_ids") or [])}


def card_item_statuses(db: Session, card_ids=None) -> dict[tuple, ItemStatus]:
    stmt = select(CardItemReview).order_by(CardItemReview.created_at, CardItemReview.id)
    if card_ids is not None:
        stmt = stmt.where(CardItemReview.card_id.in_(list(card_ids)))
    newest: dict[tuple, dict] = {}
    for r in db.scalars(stmt):
        newest.setdefault((r.card_id, r.item_type, r.item_id), {})[r.reviewer_id] = r
    out = {}
    for key, by_rev in newest.items():
        latest = sorted(by_rev.values(), key=lambda r: (r.created_at, r.id), reverse=True)
        counts = {v: sum(1 for r in latest if r.verdict == v) for v in ITEM_VERDICTS}
        status = ("rejected" if counts["reject"] else "flagged" if counts["flag"]
                  else "approved" if counts["approve"] else "unreviewed")
        out[key] = ItemStatus(status=status, counts=counts, latest=latest)
    return out


def cards_for_entry(db: Session, entry_id: str) -> list[CropCard]:
    return [c for c in db.scalars(select(CropCard).order_by(CropCard.id))
            if entry_id in (card_record(c).get("related_qa_ids") or [])]


@dataclass
class CardImportResult:
    created: int = 0
    updated: int = 0
    unchanged: int = 0
    errors: list[str] = field(default_factory=list)

    def summary(self) -> str:
        return f"cards created={self.created} updated={self.updated} unchanged={self.unchanged} errors={len(self.errors)}"


def import_cards(db: Session, lines, source_file: str = "") -> CardImportResult:
    result = CardImportResult()
    for lineno, line in enumerate(lines, start=1):
        if isinstance(line, bytes):
            line = line.decode("utf-8-sig")
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            rec = json.loads(line)
            if not isinstance(rec, dict) or not _text(rec.get("id")):
                raise ValueError("card needs an id")
        except (json.JSONDecodeError, ValueError) as exc:
            result.errors.append(f"line {lineno}: {exc}")
            continue
        fields = dict(crop_ar=_text(rec.get("crop_ar"), 200), crop_en=_text(rec.get("crop_en"), 200),
                      category=_text(rec.get("category"), 100), raw_json=json.dumps(rec, ensure_ascii=False),
                      source_file=source_file[:300])
        card = db.get(CropCard, _text(rec["id"], 120))
        if card is None:
            db.add(CropCard(id=_text(rec["id"], 120), **fields))
            result.created += 1
        elif card_record(card) != rec or card.crop_ar != fields["crop_ar"]:
            for k, v in fields.items():
                setattr(card, k, v)
            card.updated_at = now()
            result.updated += 1
        else:
            result.unchanged += 1
        db.flush()
    db.commit()
    return result
