import json, re, html, sys
import reverse_geocoder as rg
def strip(s): return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
SY = ("Syria", "Aleppo", "Damascus", "Homs", "Hama", "Idlib", "Latakia", "Tartus", "Daraa", "Suwayda", "Raqqa", "Hasakah", "Deir ez-Zor", "Quneitra", "Palmyra", "سوريا", "حمص", "حماه", "حلب", "ادلب", "إدلب", "اللاذقية", "طرطوس", "درعا", "السويداء", "الرستن")
def rows_of(data):
    rows = []
    for q, pages in data.items():
        for p in pages:
            if p.get("ns") != 6 or not p.get("imageinfo"): continue
            ii = p["imageinfo"][0]; em = ii.get("extmetadata", {}); v = lambda k: strip(em.get(k, {}).get("value", ""))
            cats = [c["title"] for c in p.get("categories", [])]
            lat = lon = None; src = ""
            if p.get("coordinates"):
                lat, lon = p["coordinates"][0]["lat"], p["coordinates"][0]["lon"]; src = "Commons file coordinates"
            elif v("GPSLatitude"):
                try: lat, lon = float(v("GPSLatitude")), float(v("GPSLongitude")); src = "EXIF GPS"
                except ValueError: pass
            rows.append({"q": q, "title": p["title"], "thumb": ii.get("thumburl"), "url": ii.get("url"), "page": ii.get("descriptionurl"),
                         "license": v("LicenseShortName"), "license_url": v("LicenseUrl"), "artist": v("Artist")[:200],
                         "date": v("DateTimeOriginal")[:40], "desc": v("ImageDescription")[:400], "lat": lat, "lon": lon, "loc_src": src,
                         "syria_cats": [c for c in cats if any(w in c for w in SY)], "syria_title": any(w in p["title"] for w in SY), "cats": cats})
    pts = [(r["lat"], r["lon"]) for r in rows if r["lat"] is not None]
    g = iter(rg.search(pts, mode=1)) if pts else iter([])
    for r in rows:
        r["cc"] = r["admin1"] = ""
        if r["lat"] is not None:
            x = next(g); r["cc"], r["admin1"] = x["cc"], x["admin1"]
    return rows
if __name__ == "__main__":
    rows = rows_of(json.load(open(sys.argv[1])))
    for r in rows:
        if r["cc"] == "SY" or r["syria_cats"] or r["syria_title"]:
            print(r["q"][:20], "|", r["title"][5:90], "|", r["license"], "|", r["lat"], r["lon"], r["cc"], r["admin1"], "|", r["syria_cats"][:2], "|", r["date"][:10])
