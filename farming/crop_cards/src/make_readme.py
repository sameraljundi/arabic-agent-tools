#!/usr/bin/env python3
import json, os
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)
cards=[json.loads(l) for l in open(os.path.join(OUT,'syrian_crop_cards_v1.jsonl'),encoding='utf-8')]
s=json.load(open(os.path.join(HERE,'summary.json')))
src={}
for c in cards:
    for x in c['sources']:
        src.setdefault(x['id'],dict(x,cards=[]))['cards'].append(c['id'])
L=[]
L.append("# Syrian crop and tree planting cards — v1 (draft)\n")
L.append("Built 2026-12-31 to 2027-01-01. **A draft that needs review by an agronomist before anyone relies on it.**\n")
L.append("One card per crop or tree grown in Syria: where it grows best (governorates and agricultural stability zones 1–5), soil and water needs, varieties, planting time and method, propagation and spacing for trees, water and fertiliser in general terms, main pests and diseases (linked to the Q&A entries in `../v2/` by id), harvest and storage, a short Syrian-dialect summary, and located photos.\n")
L.append("Text is in simple Modern Standard Arabic. No pesticide brands or doses are given: cards point to the product label and the local extension unit.\n")
L.append("## Files\n")
L.append("- `syrian_crop_cards_v1.jsonl` — full cards, one JSON object per line, every fact with its source ids, source types, confidence and a `review` flag.")
L.append("- `syrian_crop_cards_v1.csv` — one row per card, sections joined with ` | ` (UTF-8 with BOM for Excel).")
L.append("- `syrian_crop_cards_v1.md` — readable version.")
L.append("- `src/` — `cards/*.json` (hand-written cards), `sources.json` (source registry), `build.py` (validates and builds), `make_readme.py`.\n")
L.append("## Counts\n")
L.append(f"- Cards: {s['cards']} ({', '.join(f'{k} {v}' for k,v in s['by_type'].items())})")
L.append(f"- Facts: {s['facts']}, of which {s['facts_need_review']} are flagged for a reviewer check")
L.append(f"- Cards with a photo: {s['with_image']} (first photo located in Syria: {s['image_from_syria']})")
L.append(f"- Sources cited: {s['sources']} (each page was fetched whole, not a search snippet, and read through a summarising web reader, so a figure could still carry a reading error; a few long PDFs were read to about their first 100,000 characters)\n")
L.append("Cards: " + ", ".join(f"{c['crop_en']} ({c['crop_ar']})" for c in cards) + "\n")
L.append("## How facts are marked\n")
L.append("Each fact carries `src` (source ids), `source_types`, `conf` (high/medium/low) and `review`. Source types: `syria_official`, `syria_research`, `syria_news`, `intl_org`, `neighbour_country` (Jordan, Lebanon, Iraq, Palestine guidance — labelled in the Arabic text as إرشاد أردني etc.), `general_guide` (non-Syrian general guides), `local_farmer_knowledge` (public posts or reports of local practice, written as general know-how with no names; always `review: true` and never high confidence). Facts from a neighbouring country are written as such in the Arabic text so a reader knows they may need local adjustment.\n")
L.append("## Photos\n")
L.append("Photos come from GBIF records with coordinates (iNaturalist research-grade observations, Pl@ntNet observations, and herbarium specimens), searched in Syria first. Where Syria had none, records from Lebanon or southern Turkey near the Syrian border are used and marked `not_from_syria`. Records with Golan coordinates are left out. A few photos come from Wikimedia Commons: their coordinates are the camera location written on the file page, or, where the page has none, `lat`/`lon` are empty and the place name is copied from the uploader's description (`location_source: commons_description_place_name`). When a photo shows a related species (for example wild Syrian sage instead of garden sage), `species_shown` names it and the `note` asks the reviewer to decide. Each image records its URL, record page, licence, creator, latitude/longitude, place, how the location is known, date and a `location_badge` (`from_syria` / `not_from_syria` / `location_unknown`). Coordinates are copied from the record, never inferred. Licences vary: CC0, CC BY, CC BY-SA, and some CC BY-NC or CC BY-NC-ND (non-commercial only) — check the licence before any commercial use. `visual_check: not_done` means nobody has yet looked at the picture to confirm it shows the crop well; reviewers should do that.\n")
L.append("## Tried and could not read (counted as tried, not worked around)\n")
L.append("- Syrian Ministry of Agriculture PDFs on moaar.gov.sy (wheat variety guide, production plan): the site is unreachable from the build environment.")
L.append("- Food Security Cluster agricultural calendar for 15 and 28 major crops in NW Syria (fscluster.org): the site refused the request.")
L.append("- FAO Syria crisis crop calendar PDF: readable only as a crop list, without months.\n")
L.append("## Sources\n")
for k,x in sorted(src.items()):
    L.append(f"- `{k}` — {x['title']} — {x['publisher']} {x['date']} [{x['type']}] {x['url']} (cards: {', '.join(x['cards'])})")
open(os.path.join(OUT,'README.md'),'w',encoding='utf-8').write("\n".join(L)+"\n")
print('readme ok')
