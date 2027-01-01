"""Stream the iNaturalist open-data metadata tarball from stdin and keep only rows for
observations inside a Levant box (lat 29-38, lon 34-43.5), their photos, observers and all taxa."""
import sys, tarfile, io, json, time
OUT = sys.argv[1]
LAT = (29.0, 38.0); LON = (34.0, 43.5)
obs = {}          # uuid -> row
observers = set()
t0 = time.time()
def lines_of(ef, size=1 << 24):
    rest = b""
    while True:
        chunk = ef.read(size)
        if not chunk:
            break
        chunk = rest + chunk
        parts = chunk.split(b"\n")
        rest = parts.pop()
        for p in parts:
            yield p.decode("utf-8", "replace") + "\n"
    if rest:
        yield rest.decode("utf-8", "replace") + "\n"

import os
PRE = f"{OUT}/observations.tsv"
preloaded = False
if os.path.exists(PRE) and os.environ.get("REUSE_OBS") == "1":
    with open(PRE) as fh:
        hdr = fh.readline().rstrip("\n").split("\t"); hi = {h: i for i, h in enumerate(hdr)}
        for line in fh:
            p = line.rstrip("\n").split("\t")
            obs[p[hi["observation_uuid"]]] = 1; observers.add(p[hi["observer_id"]])
    preloaded = True
    print("preloaded", len(obs), "observations", flush=True)

tf = tarfile.open(fileobj=sys.stdin.buffer, mode="r|")
for m in tf:
    if not m.isfile():
        continue
    name = m.name.rsplit("/", 1)[-1]
    f = lines_of(tf.extractfile(m))
    header = next(f).rstrip("\n").split("\t")
    idx = {h: i for i, h in enumerate(header)}
    print(time.strftime("%H:%M:%S"), "member", name, header, flush=True)
    n = kept = 0
    if name == "observations.csv" and preloaded:
        for _ in f:
            pass
    elif name == "observations.csv":
        ila, ilo, iu = idx["latitude"], idx["longitude"], idx["observation_uuid"]
        with open(f"{OUT}/observations.tsv", "w") as out:
            out.write("\t".join(header) + "\n")
            for line in f:
                n += 1
                p = line.rstrip("\n").split("\t")
                try:
                    la = float(p[ila]); lo = float(p[ilo])
                except (ValueError, IndexError):
                    continue
                if LAT[0] <= la <= LAT[1] and LON[0] <= lo <= LON[1]:
                    obs[p[iu]] = 1; observers.add(p[idx["observer_id"]]); kept += 1
                    out.write(line if line.endswith("\n") else line + "\n")
                if n % 20000000 == 0:
                    print(time.strftime("%H:%M:%S"), name, n, kept, flush=True)
    elif name == "photos.csv":
        iu = idx["observation_uuid"]
        with open(f"{OUT}/photos.tsv", "w") as out:
            out.write("\t".join(header) + "\n")
            for line in f:
                n += 1
                p = line.split("\t", iu + 1)
                if len(p) > iu and p[iu] in obs:
                    kept += 1; out.write(line if line.endswith("\n") else line + "\n")
                if n % 50000000 == 0:
                    print(time.strftime("%H:%M:%S"), name, n, kept, flush=True)
    elif name == "observers.csv":
        with open(f"{OUT}/observers.tsv", "w") as out:
            out.write("\t".join(header) + "\n")
            for line in f:
                n += 1
                p = line.split("\t", 1)
                if p[0] in observers:
                    kept += 1; out.write(line if line.endswith("\n") else line + "\n")
    elif name != "taxa.csv":
        for _ in f:
            pass
    else:  # taxa.csv: keep whole
        with open(f"{OUT}/{name.replace('.csv', '.tsv')}", "w") as out:
            out.write("\t".join(header) + "\n")
            for line in f:
                n += 1; kept += 1; out.write(line if line.endswith("\n") else line + "\n")
    print(time.strftime("%H:%M:%S"), "done", name, n, kept, round(time.time() - t0), flush=True)
print("ALL DONE", flush=True)
