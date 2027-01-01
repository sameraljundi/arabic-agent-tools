#!/usr/bin/env python3
"""Build the crop-card dataset from src/cards/*.json and src/sources.json.

Outputs (in the parent folder): syrian_crop_cards_v1.jsonl, .csv, .md
Each card is a draft that needs agronomist review.
"""
import csv
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
VERSION = "v1"
BASE = f"syrian_crop_cards_{VERSION}"

SECTION_ORDER = [
    ("where", "أين يُزرع في سوريا"),
    ("soil_water", "التربة والمطر أو الري"),
    ("varieties", "الأصناف"),
    ("planting_time", "موعد الزراعة"),
    ("planting_how", "طريقة الزراعة"),
    ("propagation", "الإكثار"),
    ("spacing_pit", "المسافات وحفرة الغرس"),
    ("young_tree_care", "رعاية الغراس الصغيرة"),
    ("years_to_bearing", "العمر حتى الإثمار أو النضج"),
    ("drought_tolerance", "تحمل الجفاف"),
    ("water_fertiliser", "الري والتسميد بشكل عام"),
    ("pests_diseases", "أهم الآفات والأمراض"),
    ("harvest", "الحصاد أو القطاف"),
    ("storage", "التخزين"),
    ("local_knowledge", "خبرة محلية (تحتاج تأكيد المراجعين)"),
]
SECTION_KEYS = {k for k, _ in SECTION_ORDER}
SOURCE_TYPES = {
    "syria_official", "syria_research", "syria_news", "intl_org", "neighbour_country",
    "general_guide", "local_farmer_knowledge",
}
TYPE_AR = {
    "syria_official": "جهة رسمية سورية",
    "syria_research": "بحث علمي سوري",
    "syria_news": "خبر سوري",
    "intl_org": "منظمة دولية",
    "neighbour_country": "إرشاد من بلد مجاور",
    "general_guide": "دليل عام غير سوري",
    "local_farmer_knowledge": "خبرة مزارعين محليين",
}
SAFETY_NOTE = ("لا نذكر أسماء تجارية أو جرعات للمبيدات والأسمدة الكيميائية في هذه البطاقة: اتبع ملصق المنتج "
               "واسأل الوحدة الإرشادية الزراعية القريبة قبل أي رش أو تسميد.")


def load():
    sources = json.load(open(os.path.join(HERE, "sources.json"), encoding="utf-8"))
    for sid, s in sources.items():
        if s["type"] not in SOURCE_TYPES:
            sys.exit(f"source {sid}: bad type {s['type']}")
    cards = []
    for path in sorted(glob.glob(os.path.join(HERE, "cards", "*.json"))):
        c = json.load(open(path, encoding="utf-8"))
        cards.append(c)
    return sources, cards


def check(card, sources, qa_ids):
    errs = []
    for k in card["sections"]:
        if k not in SECTION_KEYS:
            errs.append(f"unknown section {k}")
        for f in card["sections"][k]:
            if not f.get("src"):
                errs.append(f"{k}: fact without source: {f['t'][:40]}")
            for s in f.get("src", []):
                if s not in sources:
                    errs.append(f"{k}: unknown source {s}")
            if f.get("conf") not in ("high", "medium", "low"):
                errs.append(f"{k}: bad conf")
    for q in card.get("related_qa_ids", []):
        if q not in qa_ids:
            errs.append(f"unknown QA id {q}")
    return errs


def enrich(card, sources):
    used = []
    for k, facts in card["sections"].items():
        for f in facts:
            types = sorted({sources[s]["type"] for s in f["src"]})
            f["source_types"] = types
            if "local_farmer_knowledge" in types:
                f["review"] = True
                if f["conf"] == "high":
                    f["conf"] = "medium"
            f.setdefault("review", False)
            for s in f["src"]:
                if s not in used:
                    used.append(s)
    card["sources"] = [dict(id=s, **sources[s]) for s in used]
    card["source_type_counts"] = {}
    for s in used:
        t = sources[s]["type"]
        card["source_type_counts"][t] = card["source_type_counts"].get(t, 0) + 1
    card["needs_reviewer_check"] = any(f["review"] for fs in card["sections"].values() for f in fs)
    card["status"] = "draft_needs_agronomist_review"
    card["safety_note_ar"] = SAFETY_NOTE
    return card


def md_card(c):
    lines = [f"## {c['crop_ar']} ({c['crop_en']}, *{c['scientific_name']}*)", ""]
    lines.append(f"- المعرّف: `{c['id']}` · النوع: {c['card_type']} · الفئة: {c['category']} · حتى تاريخ: {c['as_of']}")
    if c.get("zones"):
        lines.append(f"- مناطق الاستقرار: {', '.join(str(z) for z in c['zones'])}")
    if c.get("flags"):
        lines.append(f"- تنبيهات: {', '.join(c['flags'])}")
    lines.append(f"- بالعامية: {c['summary_syrian']}")
    lines.append("")
    for k, title in SECTION_ORDER:
        facts = c["sections"].get(k)
        if not facts:
            continue
        lines.append(f"### {title}")
        for f in facts:
            refs = ", ".join(f["src"])
            mark = " ⚠️ يحتاج تأكيد" if f["review"] else ""
            lines.append(f"- {f['t']} [{refs}; ثقة: {f['conf']}]{mark}")
        lines.append("")
    if c.get("related_qa_ids"):
        lines.append("### أسئلة مرتبطة في مجموعة الأسئلة والأجوبة")
        lines.append(", ".join(c["related_qa_ids"]))
        lines.append("")
    if c.get("images"):
        lines.append("### الصور")
        for im in c["images"]:
            lines.append(
                f"- [{im['location_badge']}] {im.get('place_name','')} ({im.get('lat','')}, {im.get('lon','')}) · "
                f"{im['license']} · {im.get('creator','')} · {im['image_page_url']} · "
                f"{im['kind']} · فحص بصري: {im.get('visual_check','not_done')}"
            )
        lines.append("")
    lines.append("### المصادر")
    for s in c["sources"]:
        lines.append(f"- `{s['id']}` {s['title']} — {s['publisher']} {s['date']} ({TYPE_AR[s['type']]}) {s['url']}")
    if c.get("gaps"):
        lines.append("")
        lines.append("### نواقص معروفة")
        for g in c["gaps"]:
            lines.append(f"- {g}")
    lines.append("")
    return "\n".join(lines)


def main():
    sources, cards = load()
    qa_path = os.path.join(OUT, "..", "v2", "syrian_farming_qa_v2.jsonl")
    if not os.path.exists(qa_path):  # layout in the GitHub repo: farming/qa/v2/
        qa_path = os.path.join(OUT, "..", "qa", "v2", "syrian_farming_qa_v2.jsonl")
    qa_ids = {json.loads(l)["id"] for l in open(qa_path, encoding="utf-8")}
    bad = False
    for c in cards:
        e = check(c, sources, qa_ids)
        if e:
            bad = True
            print(c["id"], e)
    if bad:
        sys.exit(1)
    cards = [enrich(c, sources) for c in cards]
    with open(os.path.join(OUT, BASE + ".jsonl"), "w", encoding="utf-8") as f:
        for c in cards:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    with open(os.path.join(OUT, BASE + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
        cols = ["id", "crop_ar", "crop_en", "scientific_name", "category", "card_type", "zones", "summary_syrian"]
        cols += [k for k, _ in SECTION_ORDER]
        cols += ["related_qa_ids", "image_url", "image_location_badge", "image_place", "image_license",
                 "source_urls", "needs_reviewer_check", "flags", "as_of", "status"]
        w = csv.writer(f)
        w.writerow(cols)
        for c in cards:
            im = c["images"][0] if c.get("images") else {}
            row = [c["id"], c["crop_ar"], c["crop_en"], c["scientific_name"], c["category"], c["card_type"],
                   " ".join(str(z) for z in c.get("zones", [])), c["summary_syrian"]]
            for k, _ in SECTION_ORDER:
                row.append(" | ".join(f["t"] for f in c["sections"].get(k, [])))
            row += [" ".join(c.get("related_qa_ids", [])), im.get("image_url", ""), im.get("location_badge", ""),
                    im.get("place_name", ""), im.get("license", ""),
                    " ".join(s["url"] for s in c["sources"]), c["needs_reviewer_check"],
                    " ".join(c.get("flags", [])), c["as_of"], c["status"]]
            w.writerow(row)
    with open(os.path.join(OUT, BASE + ".md"), "w", encoding="utf-8") as f:
        f.write(f"# بطاقات زراعة المحاصيل والأشجار في سوريا ({VERSION}، مسودة تحتاج مراجعة مهندس زراعي)\n\n")
        f.write(SAFETY_NOTE + "\n\n")
        for c in cards:
            f.write(md_card(c) + "\n")
    # summary for README
    summary = {
        "cards": len(cards),
        "by_type": {},
        "with_image": sum(1 for c in cards if c.get("images")),
        "image_from_syria": sum(1 for c in cards if c.get("images") and c["images"][0]["location_badge"] == "from_syria"),
        "facts": sum(len(fs) for c in cards for fs in c["sections"].values()),
        "facts_need_review": sum(1 for c in cards for fs in c["sections"].values() for f in fs if f["review"]),
        "sources": len({s["id"] for c in cards for s in c["sources"]}),
    }
    for c in cards:
        summary["by_type"][c["card_type"]] = summary["by_type"].get(c["card_type"], 0) + 1
    json.dump(summary, open(os.path.join(HERE, "summary.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
