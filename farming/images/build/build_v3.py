"""Build Q&A v3 (v2 + images), the Syria image bank and the reports from the iNaturalist open-data extract."""
import csv, json, os, sys
from collections import Counter, defaultdict

V2 = "/mnt/project-files/farming_qa/v2/syrian_farming_qa_v2.jsonl"
OUT_QA = "/mnt/project-files/farming_qa/v3"
OUT_IMG = "/mnt/project-files/farming_qa/images"
CARDS = "/home/claude/arabic-agent-tools/farming/crop_cards/syrian_crop_cards_v1.jsonl"
SNAP = "2026-12-27"
os.makedirs(OUT_QA, exist_ok=True); os.makedirs(OUT_IMG, exist_ok=True)

LIC = {"CC0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
       "CC-BY": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
       "CC-BY-SA": ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
       "CC-BY-NC": ("CC BY-NC 4.0", "https://creativecommons.org/licenses/by-nc/4.0/"),
       "CC-BY-NC-SA": ("CC BY-NC-SA 4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/"),
       "CC-BY-NC-ND": ("CC BY-NC-ND 4.0", "https://creativecommons.org/licenses/by-nc-nd/4.0/"),
       "CC-BY-ND": ("CC BY-ND 4.0", "https://creativecommons.org/licenses/by-nd/4.0/")}
BADGE = {"syria": "from_syria", "syria_golan": "from_syria", "neighbouring": "not_from_syria"}

bank = [json.loads(l) for l in open("/tmp/work/bank_raw.jsonl")]
by_photo = {r["photo_id"]: r for r in bank}


def loc_conf(acc):
    try:
        a = float(acc)
    except (TypeError, ValueError):
        return "medium"
    return "high" if a <= 1000 else "medium" if a <= 10000 else "low"


def image_record(r, extra=None):
    extra = extra or {}
    lic, lic_url = LIC.get(r["license"], (r["license"], ""))
    verified = bool(extra.get("gbif_id"))
    if not verified:  # the open-data export gives the licence type but not its version
        lic = lic.replace(" 4.0", "").replace(" 1.0", "")
    creator = r["observer_name"].strip() or r["observer_login"]
    status = r["location_status"]
    cc = extra.get("country_override") or r["cc"]
    note = ""
    if status == "syria_golan":
        note = "Golan Heights (Syrian territory under Israeli occupation); the observer may list it under Israel."
    rec = {
        "image_id": f"inat-photo-{r['photo_id']}",
        "kind": "field_photo",
        "image_url": f"https://inaturalist-open-data.s3.amazonaws.com/photos/{r['photo_id']}/medium.{r['extension']}",
        "original_url": f"https://inaturalist-open-data.s3.amazonaws.com/photos/{r['photo_id']}/original.{r['extension']}",
        "image_page_url": f"https://www.inaturalist.org/photos/{r['photo_id']}",
        "observation_url": (f"https://www.inaturalist.org/observations/{extra['obs_id']}" if extra.get("obs_id")
                            else f"https://www.inaturalist.org/observations/{r['observation_uuid']}"),
        "gbif_id": extra.get("gbif_id", ""),
        "license": lic, "license_url": lic_url,
        "license_note": ("" if verified else "Licence type from the iNaturalist open-data export, which gives no version; "
                         "iNaturalist's current licences are version 4.0. The photo page shows the exact licence."),
        "commercial_use_allowed": "NC" not in r["license"],
        "derivatives_allowed": "ND" not in r["license"],
        "creator": creator,
        "attribution": f"© {creator}, {lic}, via iNaturalist",
        "scientific_name": r["taxon_name"], "taxon_rank": r["rank"], "inat_taxon_id": r["taxon_id"],
        "identification": r["quality_grade"],
        "lat": round(float(r["latitude"]), 6), "lon": round(float(r["longitude"]), 6),
        "coordinate_uncertainty_m": float(r["positional_accuracy"]) if r["positional_accuracy"] else None,
        "place_name": r["place"], "region": extra.get("region_override") or r["admin1"], "country": cc,
        "location_status": status, "location_badge": BADGE.get(status, "location_unknown"), "location_note": note,
        "location_source": (f"iNaturalist observation coordinates (open-data export {SNAP}); country and governorate "
                            + ("from the GBIF record" if extra.get("country_override") else "from the nearest GeoNames place")),
        "date_taken": r["observed_on"], "location_confidence": loc_conf(r["positional_accuracy"]),
        "dataset": "iNaturalist open data (photos licensed by their authors)",
        "visual_check": "not_done",
        "group": r["group"], "interest": r["interest"],
    }
    if extra:
        rec.update({k: extra[k] for k in ("shows", "shows_ar", "match_confidence", "reviewer_note", "needs_reviewer_check") if k in extra})
        rec["visual_check"] = "done_by_claude"
    return rec


def commons_record(s):
    rec = {k: v for k, v in s.items() if k != "commons"}
    rec.update({"observation_url": "", "gbif_id": "", "license_note": "Licence checked on the Wikimedia Commons file page.",
                "coordinate_uncertainty_m": None, "location_note": "", "identification": "",
                "dataset": "Wikimedia Commons", "visual_check": "done_by_claude", "taxon_rank": "", "inat_taxon_id": ""})
    return rec


# ------------------------------------------------------------------ Q&A v3
sel = json.load(open("/tmp/work/build/selection.json"))
NEEDED_NONE = {
    "v2-001": "No openly licensed, located photo of wheat stripe rust from Syria or a neighbouring country was found (iNaturalist, GBIF, Pl@ntNet). Open sets exist from Ethiopia and elsewhere.",
    "v2-002": "Same gap as v2-001: no located photos of stripe or leaf rust on wheat in the region.",
    "v2-003": "No located open photo of wheat stem rust in the region; CIMMYT's Flickr photos (CC BY-NC-SA) are from Kenya and Mexico.",
    "v2-006": "No located open photo of common bunt (Tilletia) in the region.",
    "v2-010": "Potato virus symptoms: no located open photo in the region.",
    "v2-011": "Potato late blight: no located open photo in the region. PlantVillage has lab photos (CC BY-SA 3.0) with no location.",
    "v2-012": "Same gap as v2-011.",
    "v2-013": "Potato early blight: no located open photo in the region; PlantVillage lab photos only.",
    "v2-021": "Dubas bug on date palm: no open photo in Syria or neighbours (the entry borrows an Iraqi guide).",
    "v2-022": "Lesser date moth: no open photo in the region.",
    "v2-023": "Long-horned date palm stem borer: no open photo in the region.",
    "v2-024": "Sticky traps: a generic photo would do, but no located, openly licensed one was found.",
    "v2-026": "Water harvesting structures (V-shaped bunds): photos exist in the Mercy Corps/OCHA catalogue and ICARDA reports, licence not stated.",
    "v2-027": "Crescent stone bunds: same as v2-026.",
    "v2-028": "Planting pits (zai): same as v2-026.",
    "v2-029": "Earth bunds: same as v2-026.",
    "v2-030": "Rooftop rainwater harvesting: no located open photo found.",
    "v2-033": "Stone check dams: same as v2-026.",
    "v2-034": "Underground cisterns: same as v2-026.",
    "v2-041": "Underground grain pits: no open photo found.",
    "v2-048": "Potato tuber rot in store: no located open photo found.",
    "v2-049": "Seasonal wadi storage: same as v2-026.",
    "v2-055": "Peste des petits ruminants: no open, located photo of sick animals; a photo of healthy goats would not help diagnosis.",
    "v2-059": "Saffron: only one located photo in the region (south-east Turkey, Pl@ntNet, CC BY-SA) and its host could not be opened here to check it.",
    "v2-060": "Saffron: same as v2-059.",
    "v2-062": "Saffron: same as v2-059.",
    "v2-063": "Anise: no located open photo in Syria or neighbours.",
    "v2-064": "Cumin wilt: no located open photo of cumin in the region.",
    "v2-068": "Oyster mushroom: the Syrian photos are wild mushrooms; left out so the entry's warning about wild mushrooms is not undercut.",
    "v2-071": "Lentil: the only located photos are of a wild lentil relative (Vicia lens subsp. odemensis) in the Golan, not the cultivated crop.",
}
cards = [json.loads(l) for l in open(CARDS)]
card_refs = defaultdict(list)
for c in cards:
    for q in c.get("related_qa_ids") or []:
        card_refs[q].append({"title": f"بطاقة محصول: {c['crop_ar']} ({c['crop_en']})",
                             "url": "https://github.com/sameraljundi/arabic-agent-tools/blob/main/farming/crop_cards/syrian_crop_cards_v1.md",
                             "kind": "crop_card", "card_id": c["id"]})
out_rows = []
for line in open(V2):
    d = json.loads(line)
    d["id_v2"] = d["id"]
    spec = sel.get(d["id"], [])
    if spec and "same_as" in spec[0]:
        spec = sel[spec[0]["same_as"]]
    d["images"] = [commons_record(s) if s.get("commons") else image_record(by_photo[s["photo"]], s) for s in spec]
    if d["images"]:
        d["image_status"] = "has_images"
        d["image_note"] = ""
    elif d["id"] in NEEDED_NONE:
        d["image_status"] = "needed_none_found"
        d["image_note"] = NEEDED_NONE[d["id"]]
    else:
        d["image_status"] = "not_needed"
        d["image_note"] = "Advice or background answer; a picture would not help recognise anything."
    d["reference_links"] = card_refs.get(d["id"], [])
    d["needs_reviewer_check"] = any(i.get("needs_reviewer_check") for i in d["images"])
    d["as_of"] = "2027-01-01"
    out_rows.append(d)

with open(f"{OUT_QA}/syrian_farming_qa_v3.jsonl", "w") as fh:
    for d in out_rows:
        fh.write(json.dumps(d, ensure_ascii=False) + "\n")
with open(f"{OUT_QA}/syrian_farming_qa_v3.csv", "w", newline="", encoding="utf-8-sig") as fh:
    cols = ["id", "topic", "audience", "question_syrian_dialect", "answer_msa", "source_urls", "safety_critical",
            "time_sensitive", "confidence", "image_status", "image_count", "image_urls", "image_credits",
            "image_locations", "image_note"]
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
    for d in out_rows:
        w.writerow({**{k: d.get(k, "") for k in cols},
                    "source_urls": " ".join(d["source_urls"]), "image_count": len(d["images"]),
                    "image_urls": " ".join(i["image_url"] for i in d["images"]),
                    "image_credits": " | ".join(i["attribution"] for i in d["images"]),
                    "image_locations": " | ".join(f"{i['place_name']}, {i['region']} ({i['country']}; {i['location_status']}) {i['lat']},{i['lon']}" for i in d["images"])})
with open(f"{OUT_QA}/syrian_farming_qa_v3.md", "w") as fh:
    fh.write("# Syrian farming Q&A — v3 (v2 plus pictures)\n\nDraft: not yet reviewed by an agronomist or vet.\n\n")
    for d in out_rows:
        fh.write(f"## {d['id']} · {d['topic']}\n\n**س:** {d['question_syrian_dialect']}\n\n**ج:** {d['answer_msa']}\n\n")
        for i in d["images"]:
            fh.write(f"![{i.get('shows_ar','')}]({i['image_url']})\n\n*{i.get('shows_ar','')}* — {i['attribution']}. "
                     f"Location: {i['place_name']}, {i['region']} ({i['country']}, {i['location_status']}), {i['lat']}, {i['lon']}, {i['date_taken']}. "
                     f"[Photo page]({i['image_page_url']})\n\n")
            if i.get("reviewer_note"):
                fh.write(f"> Reviewer note: {i['reviewer_note']}\n\n")
        if not d["images"] and d["image_status"] == "needed_none_found":
            fh.write(f"*No picture yet:* {d['image_note']}\n\n")

# ------------------------------------------------------------------ image bank
syria = [r for r in bank if r["location_status"] in ("syria", "syria_golan")]
QA_RELEVANT = {"Triticum", "Hordeum vulgare", "Vicia lens", "Lens culinaris", "Cicer arietinum", "Vicia faba", "Olea europaea",
               "Crocus sativus", "Pimpinella anisum", "Cuminum cyminum", "Foeniculum vulgare", "Coriandrum sativum",
               "Trigonella foenum-graecum", "Solanum tuberosum", "Phoenix dactylifera", "Atriplex halimus", "Atriplex nummularia",
               "Bactrocera oleae", "Zeuzera pyrina", "Eurygaster", "Aelia", "Aphididae", "Aleyrodidae", "Cicadellidae",
               "Ommatissus lybicus", "Batrachedra amydraula", "Jebusaea hammerschmidti", "Rhynchophorus ferrugineus",
               "Puccinia", "Tilletia", "Phytophthora", "Alternaria", "Sitophilus", "Tribolium", "Rhyzopertha dominica",
               "Trogoderma granarium", "Plodia interpunctella", "Bruchus", "Callosobruchus", "Ovis aries", "Capra hircus",
               "Bos taurus", "Pistacia vera", "Vitis vinifera", "Punica granatum", "Citrus", "Malus domestica",
               "Gossypium", "Cucumis sativus", "Solanum lycopersicum", "Pleurotus ostreatus", "Ceratitis capitata",
               "Prays oleae", "Saissetia oleae", "Euphyllura", "Venturia oleaginea", "Pseudomonas savastanoi", "Verticillium",
               "Tuta absoluta", "Phthorimaea operculella", "Helicoverpa armigera", "Capnodis", "Schistocerca gregaria",
               "Locusta migratoria", "Orobanche", "Phelipanche", "Cuscuta"}
neigh = [r for r in bank if r["location_status"] == "neighbouring" and r["interest"] in QA_RELEVANT]
with open(f"{OUT_IMG}/syria_image_bank_v1.jsonl", "w") as fh:
    for r in syria:
        fh.write(json.dumps(image_record(r), ensure_ascii=False) + "\n")
with open(f"{OUT_IMG}/neighbours_image_bank_v1.jsonl", "w") as fh:
    for r in neigh:
        fh.write(json.dumps(image_record(r), ensure_ascii=False) + "\n")
# summary table
summ = defaultdict(Counter)
for r in syria + neigh:
    k = (r["group"], r["interest"])
    summ[k][r["location_status"]] += 1
    summ[k]["research_" + r["location_status"]] += r["quality_grade"] == "research"
    summ[k]["commercial_ok"] += "NC" not in r["license"]
with open(f"{OUT_IMG}/image_bank_summary_v1.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["group", "taxon", "photos_syria", "research_grade_syria", "photos_golan", "research_grade_golan",
                "photos_neighbours", "research_grade_neighbours", "photos_commercial_use_ok"])
    for (g, t), c in sorted(summ.items(), key=lambda kv: (kv[0][0], -kv[1]["syria"])):
        w.writerow([g, t, c["syria"], c["research_syria"], c["syria_golan"], c["research_syria_golan"],
                    c["neighbouring"], c["research_neighbouring"], c["commercial_ok"]])
stats = {
    "qa_with_images": sum(1 for d in out_rows if d["images"]),
    "qa_needed_none": sum(1 for d in out_rows if d["image_status"] == "needed_none_found"),
    "qa_not_needed": sum(1 for d in out_rows if d["image_status"] == "not_needed"),
    "qa_primary_location": Counter(d["images"][0]["location_status"] for d in out_rows if d["images"]),
    "qa_images_total": sum(len(d["images"]) for d in out_rows),
    "qa_images_unique": len({i["image_id"] for d in out_rows for i in d["images"]}),
    "bank_syria": Counter(r["location_status"] for r in syria),
    "bank_syria_obs": len({r["observation_uuid"] for r in syria}),
    "bank_syria_taxa": len({r["taxon_id"] for r in syria}),
    "bank_syria_research": sum(r["quality_grade"] == "research" for r in syria),
    "bank_syria_licenses": Counter(r["license"] for r in syria),
    "bank_neighbours": len(neigh), "bank_neighbours_cc": Counter(r["cc"] for r in neigh),
    "bank_syria_groups": Counter(r["group"] for r in syria),
}
json.dump(stats, open("/tmp/work/build/stats.json", "w"), ensure_ascii=False, indent=1, default=dict)
print(json.dumps(stats, ensure_ascii=False, indent=1, default=dict))
