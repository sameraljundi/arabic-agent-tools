import json, sys, time
sys.path.insert(0, "/tmp/work")
from commons2 import get
out = {}
for q in sys.argv[2:]:
    d = get({"action": "query", "generator": "search", "gsrsearch": q, "gsrnamespace": "6", "gsrlimit": "30",
             "prop": "imageinfo|coordinates|categories", "iiprop": "url|extmetadata|mime", "iiurlwidth": "800",
             "cllimit": "max", "clshow": "!hidden"})
    if "error" in d:
        print(q, "ERROR", d["error"].get("code"), flush=True)
    pages = d.get("query", {}).get("pages", [])
    out[q] = pages
    print(q, len(pages), flush=True)
    time.sleep(10)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False)
