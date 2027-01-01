import csv, sys, reverse_geocoder as rg
src, dst = sys.argv[1], sys.argv[2]
rows = []
with open(src) as fh:
    hdr = fh.readline().rstrip("\n").split("\t")
    for line in fh:
        p = line.rstrip("\n").split("\t")
        rows.append(dict(zip(hdr, p)))
res = rg.search([(float(r["latitude"]), float(r["longitude"])) for r in rows], mode=2)
with open(dst, "w") as out:
    out.write("\t".join(hdr + ["cc", "admin1", "place"]) + "\n")
    for r, g in zip(rows, res):
        out.write("\t".join([r.get(h, "") for h in hdr] + [g["cc"], g["admin1"], g["name"]]) + "\n")
from collections import Counter
print(Counter(g["cc"] for g in res).most_common(12))
