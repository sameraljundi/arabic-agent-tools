"""Datasets and organisations from the landscape search (farming/landscape/*.jsonl), shown on the
open /data pages. Ids are stable: a prefix plus a hash of the name."""
import hashlib
import json
from dataclasses import dataclass, field

from sqlalchemy.orm import Session

from .items import _safe_url, _text
from .models import CatalogueItem, now

KINDS = ("dataset", "organisation", "reference")
KIND_LABELS_AR = {"dataset": "مجموعة بيانات", "organisation": "جهة", "reference": "مرجع للمراجعين"}
KIND_PLURAL_AR = {"dataset": "مجموعات البيانات", "organisation": "الجهات والمنظمات", "reference": "مراجع للمراجعين"}

CATEGORY_LABELS_AR = {
    "extension_publications": "نشرات إرشادية", "remote_sensing_landcover": "استشعار عن بعد وغطاء أرضي",
    "text_qa_nlp": "نصوص وأسئلة وأجوبة", "food_security": "أمن غذائي", "pest_disease_reference": "مراجع آفات وأمراض",
    "other": "أخرى", "crop_statistics": "إحصاءات المحاصيل", "journal_corpus": "مجلات علمية",
    "plant_disease_images": "صور أمراض النبات", "tree_cover_forest": "غابات وغطاء شجري", "fire": "حرائق",
    "water_irrigation": "مياه وري", "climate_weather": "مناخ وطقس", "admin_boundaries": "حدود إدارية",
    "genetic_resources": "موارد وراثية", "pest_images": "صور الآفات", "soil": "تربة", "market_prices": "أسعار الأسواق",
    "livestock": "ثروة حيوانية", "veterinary": "طب بيطري",
}
REUSE_LABELS_AR = {"yes": "مسموح", "no": "غير مسموح", "unclear": "غير واضح", "partly": "جزئياً"}

# (field, Arabic label) in display order. Values are kept in the language they were written in.
DATASET_FIELDS = [
    ("publisher", "الناشر"), ("contents", "المحتوى"), ("size", "الحجم"), ("format", "الصيغة"),
    ("license", "الترخيص"), ("commercial_reuse", "الاستخدام التجاري"), ("redistribution", "إعادة النشر"),
    ("syria_relevance", "الصلة بسوريا"), ("quality_notes", "ملاحظات الجودة"), ("ml_use", "الاستخدام في الذكاء الاصطناعي"),
    ("source_page", "صفحة المصدر"),
]
ORG_FIELDS = [
    ("type", "النوع"), ("country_base", "المقر"), ("what_they_do_in_syrian_farming", "عملهم في الزراعة السورية"),
    ("data_or_resources", "بيانات وموارد"), ("resources_public", "الموارد متاحة للعموم"),
    ("contact_or_partnership_page", "صفحة التواصل أو الشراكة"), ("website", "الموقع"), ("notes", "ملاحظات"),
    ("verification", "التحقق"),
]


REFERENCE_FIELDS = [
    ("publisher", "الناشر"), ("topic", "الموضوع"), ("languages", "اللغات"),
    ("reviewer_check", "ما الذي يساعد المراجع على التحقق منه"), ("access", "الوصول"), ("license", "الترخيص"),
    ("source_page", "صفحة المصدر"),
]
PREFIX = {"dataset": "ds", "organisation": "org", "reference": "ref"}


def item_id(kind: str, name: str) -> str:
    prefix = PREFIX.get(kind, "ds")
    return f"{prefix}-{hashlib.sha256(name.strip().encode('utf-8')).hexdigest()[:10]}"


def record_of(item: CatalogueItem) -> dict:
    try:
        rec = json.loads(item.raw_json or "{}")
    except json.JSONDecodeError:
        return {}
    return rec if isinstance(rec, dict) else {}


def rec_hash(rec: dict) -> str:
    return hashlib.sha256(json.dumps(rec, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def fields_of(item: CatalogueItem) -> list[dict]:
    rec = record_of(item)
    spec = {"dataset": DATASET_FIELDS, "organisation": ORG_FIELDS, "reference": REFERENCE_FIELDS}.get(item.kind, DATASET_FIELDS)
    out = []
    for key, label in spec:
        val = _text(rec.get(key), 5000)
        if not val:
            continue
        if key in ("commercial_reuse", "redistribution", "resources_public"):
            head = val.split(":", 1)[0].strip().lower()
            val_ar = REUSE_LABELS_AR.get(head)
            if val_ar:
                val = val_ar + (f" ({val.split(':', 1)[1].strip()})" if ":" in val else "")
        out.append({"key": key, "label": label, "value": val, "url": _safe_url(val) if " " not in val else ""})
    return out


def summary_text(item: CatalogueItem) -> str:
    rec = record_of(item)
    text = (rec.get("contents") or rec.get("what_they_do_in_syrian_farming") or rec.get("reviewer_check")
            or rec.get("description") or "")
    return _text(text, 220)


def display_text(item: CatalogueItem) -> str:
    """The text a visitor sees and may correct, as one block."""
    return "\n".join(f"{f['label']}: {f['value']}" for f in fields_of(item))


@dataclass
class CatalogueImportResult:
    created: int = 0
    updated: int = 0
    unchanged: int = 0
    errors: list[str] = field(default_factory=list)

    def summary(self) -> str:
        return (f"catalogue created={self.created} updated={self.updated} unchanged={self.unchanged} "
                f"errors={len(self.errors)}")


def guess_kind(rec: dict) -> str:
    if "reviewer_check" in rec:
        return "reference"
    return "organisation" if "what_they_do_in_syrian_farming" in rec or "country_base" in rec else "dataset"


def upsert(db: Session, kind: str, rec: dict, source_file: str = "", community: bool = False) -> str:
    """Create or update one item. Returns created | updated | unchanged."""
    name = _text(rec.get("name"), 500)
    iid = item_id(kind, name)
    h = rec_hash(rec)
    url = _safe_url(rec.get("url") or rec.get("website") or "")
    category = _text(rec.get("category") or rec.get("type") or rec.get("topic"), 200)
    item = db.get(CatalogueItem, iid)
    if item is None:
        db.add(CatalogueItem(id=iid, kind=kind, name=name, url=url, category=category,
                             raw_json=json.dumps(rec, ensure_ascii=False), content_hash=h,
                             source_file=source_file[:300], community=community))
        return "created"
    if item.content_hash == h:
        return "unchanged"
    item.name, item.url, item.category = name, url, category
    item.raw_json, item.content_hash, item.updated_at = json.dumps(rec, ensure_ascii=False), h, now()
    return "updated"


def import_catalogue(db: Session, lines, source_file: str = "") -> CatalogueImportResult:
    result = CatalogueImportResult()
    for lineno, line in enumerate(lines, start=1):
        if isinstance(line, bytes):
            line = line.decode("utf-8-sig")
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            rec = json.loads(line)
            if not isinstance(rec, dict) or not _text(rec.get("name")):
                raise ValueError("needs a name")
        except (json.JSONDecodeError, ValueError) as exc:
            result.errors.append(f"line {lineno}: {exc}")
            continue
        outcome = upsert(db, guess_kind(rec), rec, source_file)
        setattr(result, outcome, getattr(result, outcome) + 1)
        db.flush()
    db.commit()
    return result
