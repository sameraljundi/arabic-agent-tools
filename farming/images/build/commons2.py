import json, time, urllib.parse, urllib.request, sys
UA = "farming-qa-image-research/1.0 (research script)"
API = "https://commons.wikimedia.org/w/api.php"
def get(params):
    params = {**params, "format": "json", "formatversion": "2", "maxlag": "5"}
    url = API + "?" + urllib.parse.urlencode(params)
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            ra = e.headers.get("Retry-After")
            w = int(ra) if ra and ra.isdigit() else 45 * (i + 1)
            print("  429/HTTP", e.code, "wait", w, flush=True); time.sleep(w)
        except Exception as e:
            print("  err", e, flush=True); time.sleep(30)
    return {}
cats = sys.argv[2:]
out = {}
try:
    out = json.load(open(sys.argv[1]))
except Exception:
    pass
for c in cats:
    if c in out: continue
    d = get({"action": "query", "generator": "categorymembers", "gcmtitle": c, "gcmtype": "file|subcat", "gcmlimit": "60",
             "prop": "imageinfo|coordinates|categories", "iiprop": "url|extmetadata|mime", "iiurlwidth": "800",
             "cllimit": "max", "clshow": "!hidden", "coprop": "type|name|dim|country"})
    pages = d.get("query", {}).get("pages", [])
    out[c] = pages
    print(c, len(pages), flush=True)
    json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False)
    time.sleep(8)
