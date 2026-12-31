"""Cut a seeded sample of GigaSpeechBench SYR segments into wav clips + manifest.csv."""
import csv, glob, json, os, random, re, sys, wave
src, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(os.path.join(out, "audio"), exist_ok=True)
FILLER = re.compile(r"#\s*\S+")
TAG = re.compile(r"\[[^\]]*\]")
segs = []
for jf in sorted(glob.glob(os.path.join(src, "*.json"))):
    j = json.load(open(jf, encoding="utf-8"))
    wav = jf[:-5] + ".wav"
    for s in j["segments"]:
        b, e = float(s["begin_time"]), float(s["end_time"])
        txt = " ".join(TAG.sub(" ", FILLER.sub(" ", s["text"])).split())
        if 2.0 <= e - b <= 30.0 and len(txt.split()) >= 2:
            segs.append((j["aid"], wav, b, e, txt, s.get("speaker", ""), s.get("gender", "")))
rng = random.Random(0)
rng.shuffle(segs)
per, pick = {}, []
for s in segs:
    if per.get(s[0], 0) >= 2:
        continue
    per[s[0]] = per.get(s[0], 0) + 1
    pick.append(s)
    if len(pick) >= n:
        break
rows = []
for k, (aid, wav, b, e, txt, spk, gen) in enumerate(pick):
    name = f"audio/syr_{k:03d}.wav"
    with wave.open(wav) as w:
        sr = w.getframerate(); w.setpos(int(b * sr)); frames = w.readframes(int((e - b) * sr)); params = w.getparams()
    with wave.open(os.path.join(out, name), "wb") as o:
        o.setparams(params); o.writeframes(frames)
    rows.append({"id": f"{aid.split('#')[1]}@{b:.2f}", "path": name, "text": txt,
                 "dialect": "Syrian", "speaker": f"{aid.split('#')[1]}:{spk}:{gen}"})
with open(os.path.join(out, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "clips from", len(per), "recordings,", round(sum(p[3]-p[2] for p in pick)/60, 1), "min;", len(segs), "eligible segments")
