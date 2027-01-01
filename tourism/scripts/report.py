import json, collections, sys, os, urllib.parse
b = sys.argv[1]
qs = [json.loads(l) for l in open(os.path.join(b, "data/questions.jsonl"), encoding="utf-8")]
ca = [json.loads(l) for l in open(os.path.join(b, "data/canonical_qa.jsonl"), encoding="utf-8")]
src = collections.defaultdict(lambda: {"questions": 0, "canonical_answers": 0, "types": set(), "langs": set(), "example_url": None})
for r in qs:
    d = urllib.parse.urlparse(r.get("source_url", "")).netloc.lower().removeprefix("www.")
    s = src[d]; s["questions"] += 1; s["types"].add(r.get("source_type", "")); s["langs"].add(r.get("lang", "")); s["example_url"] = s["example_url"] or r.get("source_url")
for r in ca:
    d = urllib.parse.urlparse(r.get("source_url", "")).netloc.lower().removeprefix("www.")
    s = src[d]; s["canonical_answers"] += 1; s["example_url"] = s["example_url"] or r.get("source_url")
with open(os.path.join(b, "data/sources.jsonl"), "w", encoding="utf-8") as f:
    for d, s in sorted(src.items(), key=lambda x: -(x[1]["questions"] + x[1]["canonical_answers"])):
        f.write(json.dumps({"domain": d, "questions": s["questions"], "canonical_answers": s["canonical_answers"], "source_types": sorted(s["types"]), "langs": sorted(s["langs"]), "example_url": s["example_url"]}, ensure_ascii=False) + "\n")
cats = collections.Counter(r["category"] for r in qs); langs = collections.Counter(r["lang"] for r in qs)
ct = collections.Counter((r["category"], r["lang"]) for r in qs)
L = [l for l, _ in langs.most_common()]
print("| category | total | " + " | ".join(L) + " |"); print("|---|---|" + "---|" * len(L))
for c, n in cats.most_common(): print(f"| {c} | {n} | " + " | ".join(str(ct[(c, l)]) for l in L) + " |")
print(); print("sources:", len(src))
cc = collections.Counter((r["category"], r["status"]) for r in ca)
print("canonical:", len(ca), collections.Counter(r["status"] for r in ca))
