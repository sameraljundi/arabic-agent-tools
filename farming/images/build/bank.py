import json, sys, csv
from collections import Counter, defaultdict
D = "/tmp/inat"
interest = json.load(open("/tmp/work/taxa_interest.json"))
# taxa
taxa = {}
byname = defaultdict(list)
with open(f"{D}/taxa.tsv") as fh:
    hdr = fh.readline().rstrip("\n").split("\t")
    for line in fh:
        p = line.rstrip("\n").split("\t")
        t = dict(zip(hdr, p))
        taxa[t["taxon_id"]] = t
        byname[t["name"]].append(t)
# resolve interest names -> taxon ids (active preferred)
want = {}  # taxon_id -> (group, name)
missing = []
for group, names in interest.items():
    for n in names:
        cands = byname.get(n, [])
        if not cands:
            missing.append(n); continue
        act = [c for c in cands if c["active"].lower() in ("true", "t", "1")] or cands
        for c in act:
            want[c["taxon_id"]] = (group, n)
def match(tid):
    t = taxa.get(tid)
    if not t: return None
    if tid in want: return want[tid]
    for a in reversed((t.get("ancestry") or "").split("/")):
        if a in want: return want[a]
    return None
# observers
obsr = {}
with open(f"{D}/observers.tsv") as fh:
    fh.readline()
    for line in fh:
        p = line.rstrip("\n").split("\t")
        obsr[p[0]] = (p[1] if len(p) > 1 else "", p[2] if len(p) > 2 else "")
# observations w/ geo
obs = {}
with open("/tmp/work/obs_geo.tsv") as fh:
    hdr = fh.readline().rstrip("\n").split("\t")
    for line in fh:
        o = dict(zip(hdr, line.rstrip("\n").split("\t")))
        m = match(o["taxon_id"])
        if m: o["group"], o["interest"] = m; obs[o["observation_uuid"]] = o
# photos
out = open("/tmp/work/bank_raw.jsonl", "w")
cnt = Counter(); lic = Counter(); per = defaultdict(Counter)
with open(f"{D}/photos.tsv") as fh:
    hdr = fh.readline().rstrip("\n").split("\t")
    for line in fh:
        ph = dict(zip(hdr, line.rstrip("\n").split("\t")))
        o = obs.get(ph["observation_uuid"])
        if not o: continue
        t = taxa.get(o["taxon_id"], {})
        rec = {**{k: o[k] for k in ("observation_uuid","observer_id","latitude","longitude","positional_accuracy","taxon_id","quality_grade","observed_on","cc","admin1","place","group","interest")},
               "taxon_name": t.get("name",""), "rank": t.get("rank",""),
               "photo_id": ph["photo_id"], "extension": ph["extension"], "license": ph["license"],
               "width": ph["width"], "height": ph["height"], "position": ph["position"],
               "observer_login": obsr.get(o["observer_id"], ("",""))[0], "observer_name": obsr.get(o["observer_id"], ("",""))[1]}
        la, lo = float(o["latitude"]), float(o["longitude"])
        golan = (32.62 <= la <= 33.35 and 35.62 <= lo <= 35.93) or (o["cc"] == "SY" and o["admin1"] == "Quneitra")
        rec["location_status"] = "syria_golan" if golan else ("syria" if o["cc"] == "SY" else "neighbouring")
        out.seek(out.tell())
        cnt[rec["location_status"] if golan or o["cc"] == "SY" else o["cc"]] += 1
        out.write(json.dumps(rec, ensure_ascii=False) + "\n"); lic[ph["license"]] += 1
        if rec["location_status"] == "syria": per[o["interest"]][o["quality_grade"]] += 1
print("missing names:", missing)
print("photos by country:", cnt.most_common(10))
print("licenses:", lic.most_common())
print("SY photos per interest taxon:")
for k, v in sorted(per.items(), key=lambda kv: -sum(kv[1].values())):
    print(f"  {k}: {sum(v.values())} {dict(v)}")
