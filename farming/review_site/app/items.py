"""Reviewable items attached to an entry (images, knowledge items) and reference material.

They come from the entry's source record (raw_json), so a new dataset version only needs
re-importing. Reviewers judge each item on its own with approve / reject / flag; the newest
verdict per reviewer counts:

  rejected    any counted verdict is "reject"
  flagged     otherwise, any counted verdict is "flag"
  approved    otherwise, at least one "approve"
  unreviewed  no verdicts
"""
import json
from dataclasses import dataclass, field
from urllib.parse import urlparse

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Entry, ItemReview

ITEM_TYPES = ("image", "knowledge")
ITEM_VERDICTS = ("approve", "reject", "flag")
ITEM_VERDICT_LABELS_AR = {"approve": "مناسبة", "reject": "غير مناسبة", "flag": "تحتاج تدقيق"}
ITEM_STATUS_LABELS_AR = {
    "unreviewed": "لم تُراجع", "approved": "مقبولة", "flagged": "عليها ملاحظة", "rejected": "مرفوضة",
}
LOCATION_LABELS_AR = {
    "syria": "من سوريا",
    "syria_golan": "من الجولان السوري",
    "neighbouring": "ليست من سوريا (بلد مجاور)",
    "elsewhere": "ليست من سوريا (خارج المنطقة)",
    "unknown": "الموقع غير معروف",
}
SOURCE_TYPE_LABELS_AR = {
    "published_source": "مصدر منشور",
    "local_farmer_knowledge": "خبرة مزارعين محلية",
    "image": "صورة",
    "expert": "خبير",
    "model_generated": "مولّد آلياً",
}
# Keys of the source record that this module handles (kept out of the "extra info" dump).
HANDLED_KEYS = {"images", "knowledge_items", "reference_links", "source_type", "needs_reviewer_check",
                "image_note", "image_status"}


def record_of(entry: Entry) -> dict:
    try:
        rec = json.loads(entry.raw_json or "{}")
    except json.JSONDecodeError:
        return {}
    return rec if isinstance(rec, dict) else {}


def _safe_url(u) -> str:
    """Only http(s) links are shown or used as image sources."""
    if not isinstance(u, str):
        return ""
    u = u.strip()
    try:
        p = urlparse(u)
    except ValueError:
        return ""
    return u if p.scheme in ("http", "https") and p.netloc else ""


def _text(v, limit=2000) -> str:
    if v is None:
        return ""
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)[:limit]
    return str(v).strip()[:limit]


BADGE_TO_STATUS = {"from_syria": "syria", "not_from_syria": "neighbouring", "location_unknown": "unknown",
                   "from_syria_golan": "syria_golan"}


def normalize_image(img: dict, i: int = 0) -> dict | None:
    """One image record -> display dict. Accepts the shared image schema used by the Q&A (v3) and the
    crop cards (flat: image_url, image_page_url, creator, lat, lon, place_name, country,
    location_badge ...) and an older nested "location" form."""
    if not isinstance(img, dict):
        return None
    url = _safe_url(img.get("image_url") or img.get("url"))
    if not url:
        return None
    loc = img.get("location") if isinstance(img.get("location"), dict) else {}
    g = lambda *keys: next((src[k] for k in keys for src in (img, loc) if src.get(k) not in (None, "")), None)
    status = _text(g("location_status")) or BADGE_TO_STATUS.get(_text(g("location_badge")), "")
    if status not in LOCATION_LABELS_AR:
        status = "unknown"
    return {
        "id": _text(g("image_id", "id", "gbif_id") or f"img-{i + 1}", 200),
        "kind": _text(g("kind"), 60),
        "url": url,
        "original_url": _safe_url(g("original_url")),
        "shows": _text(g("shows", "caption")),
        "shows_ar": _text(g("shows_ar", "note")),
        "scientific_name": _text(g("scientific_name"), 200),
        "source_page_url": _safe_url(g("image_page_url", "source_page_url")),
        "record_url": _safe_url(g("record_url")) or (
            f"https://www.gbif.org/occurrence/{_text(g('gbif_id'), 30)}" if _text(g("gbif_id")).isdigit() else ""),
        "dataset": _text(g("dataset"), 300),
        "license": _text(g("license"), 100),
        "license_url": _safe_url(g("license_url")),
        "commercial_use_allowed": g("commercial_use_allowed"),
        "derivatives_allowed": g("derivatives_allowed"),
        "author": _text(g("creator", "author"), 300),
        "attribution": _text(g("attribution"), 500),
        "location_status": status,
        "location_label": LOCATION_LABELS_AR[status],
        "country_code": _text(g("country", "country_code"), 10),
        "region": _text(g("region"), 200),
        "locality": _text(g("place_name", "locality"), 300),
        "lat": g("lat"), "lon": g("lon"),
        "uncertainty_m": g("coordinate_uncertainty_m", "uncertainty_m"),
        "location_source": _text(g("location_source"), 300),
        "date_taken": _text(g("date_taken"), 40),
        "location_confidence": _text(g("location_confidence", "confidence"), 40),
        "visual_check": _text(g("visual_check"), 60),
        "match_confidence": _text(g("match_confidence"), 40),
        "reviewer_note": _text(g("reviewer_note")),
        "needs_reviewer_check": bool(g("needs_reviewer_check")),
    }


def images_of(entry_or_record) -> list[dict]:
    rec = entry_or_record if isinstance(entry_or_record, dict) else record_of(entry_or_record)
    out, seen = [], set()
    for i, img in enumerate(rec.get("images") or []):
        n = normalize_image(img, i)
        if n and n["id"] not in seen:
            seen.add(n["id"])
            out.append(n)
    return out


def knowledge_items_of(entry_or_record) -> list[dict]:
    rec = entry_or_record if isinstance(entry_or_record, dict) else record_of(entry_or_record)
    out = []
    for i, it in enumerate(rec.get("knowledge_items") or []):
        if isinstance(it, str):
            it = {"text": it}
        if not isinstance(it, dict) or not _text(it.get("text")):
            continue
        stype = _text(it.get("source_type"), 60) or "published_source"
        out.append({
            "id": _text(it.get("item_id") or it.get("id") or f"k-{i + 1}", 200),
            "text": _text(it.get("text"), 5000),
            "source_type": stype,
            "source_type_label": SOURCE_TYPE_LABELS_AR.get(stype, stype),
            "source": _text(it.get("source") or it.get("source_note"), 500),
            "source_url": _safe_url(it.get("source_url")),
            "needs_reviewer_check": bool(it.get("needs_reviewer_check")),
        })
    return out


def reference_links_of(entry_or_record) -> list[dict]:
    rec = entry_or_record if isinstance(entry_or_record, dict) else record_of(entry_or_record)
    out = []
    for r in rec.get("reference_links") or []:
        if isinstance(r, str):
            r = {"url": r}
        if not isinstance(r, dict):
            continue
        url = _safe_url(r.get("url"))
        title = _text(r.get("title"), 300)
        if not url and not title:
            continue
        out.append({"url": url, "title": title or url, "kind": _text(r.get("kind"), 60),
                    "note": _text(r.get("note"), 500)})
    return out


def source_types_of(entry: Entry) -> set[str]:
    rec = record_of(entry)
    types = set()
    st = rec.get("source_type")
    if isinstance(st, str) and st.strip():
        types.add(st.strip())
    elif isinstance(st, list):
        types.update(str(s).strip() for s in st if str(s).strip())
    elif json.loads(entry.sources_json or "[]"):
        types.add("published_source")
    for k in knowledge_items_of(rec):
        types.add(k["source_type"])
    if images_of(rec):
        types.add("image")
    return types


def needs_check(entry: Entry) -> bool:
    rec = record_of(entry)
    return bool(rec.get("needs_reviewer_check")) or any(
        i["needs_reviewer_check"] for i in images_of(rec) + knowledge_items_of(rec))


@dataclass
class ItemStatus:
    status: str = "unreviewed"
    counts: dict = field(default_factory=dict)
    latest: list = field(default_factory=list)  # newest verdict per reviewer


def item_statuses(db: Session, entry_ids=None) -> dict[tuple, ItemStatus]:
    """(entry_id, item_type, item_id) -> ItemStatus."""
    stmt = select(ItemReview).order_by(ItemReview.created_at, ItemReview.id)
    if entry_ids is not None:
        stmt = stmt.where(ItemReview.entry_id.in_(list(entry_ids)))
    newest: dict[tuple, dict[int, ItemReview]] = {}
    for r in db.scalars(stmt):
        newest.setdefault((r.entry_id, r.item_type, r.item_id), {})[r.reviewer_id] = r
    out = {}
    for key, by_rev in newest.items():
        latest = sorted(by_rev.values(), key=lambda r: (r.created_at, r.id), reverse=True)
        counts = {v: sum(1 for r in latest if r.verdict == v) for v in ITEM_VERDICTS}
        if counts["reject"]:
            status = "rejected"
        elif counts["flag"]:
            status = "flagged"
        elif counts["approve"]:
            status = "approved"
        else:
            status = "unreviewed"
        out[key] = ItemStatus(status=status, counts=counts, latest=latest)
    return out
