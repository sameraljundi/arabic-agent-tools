#!/usr/bin/env python3
"""Baseline Arabic dialect speech recognition test.

Runs one or more ASR systems over a test set and scores word error rate (WER)
and character error rate (CER) after Arabic normalization, overall and per
dialect.

Test set sources (pick one):
  --manifest file.csv          CSV with columns: path,text,dialect[,speaker]
                               (path is an audio file, relative to the CSV)
  --hf-dataset NAME            a Hugging Face dataset, with --hf-config,
                               --hf-split and the column options below

Systems (any number):
  --whisper SIZE               faster-whisper model, e.g. small, medium,
                               large-v3 (repeatable)
  --hf-model MODEL_ID          any Hugging Face ASR model that works with the
                               transformers "automatic-speech-recognition"
                               pipeline (repeatable; needs torch)

Outputs, in --out:
  results.csv / results.md     WER and CER per system and dialect
  hypotheses.csv               every reference and hypothesis, for error review
"""
import argparse
import csv
import os
import re
import sys
import time
import unicodedata
from collections import defaultdict

# ---------------------------------------------------------------- normalization
_DIACRITICS = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
_TATWEEL = "\u0640"
_ALEF = re.compile(r"[\u0622\u0623\u0625\u0671]")          # آ أ إ ٱ -> ا
_PUNCT = re.compile(r"[^\w\s]|_", re.UNICODE)
_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def normalize_arabic(text: str) -> str:
    """Normalize Arabic text before scoring.

    Removes diacritics and tatweel, unifies alef forms to ا, alef maqsura ى to
    ي, taa marbuta ة to ه, hamza seats ؤ/ئ to و/ي, maps Arabic-Indic digits to
    0-9, drops punctuation (Arabic and Latin) and collapses whitespace.
    """
    if not text:
        return ""
    t = unicodedata.normalize("NFKC", text)
    t = _DIACRITICS.sub("", t).replace(_TATWEEL, "")
    t = _ALEF.sub("\u0627", t)
    t = t.replace("\u0649", "\u064A")   # ى -> ي
    t = t.replace("\u0629", "\u0647")   # ة -> ه
    t = t.replace("\u0624", "\u0648")   # ؤ -> و
    t = t.replace("\u0626", "\u064A")   # ئ -> ي
    t = t.translate(_ARABIC_DIGITS)
    t = _PUNCT.sub(" ", t)
    return " ".join(t.lower().split())


# ---------------------------------------------------------------- scoring
def score(refs, hyps):
    import jiwer
    pairs = [(r, h) for r, h in zip(refs, hyps) if r]
    if not pairs:
        return float("nan"), float("nan")
    r, h = zip(*pairs)
    h = [x if x else "<empty>" for x in h]   # jiwer rejects empty hypotheses
    return jiwer.wer(list(r), list(h)), jiwer.cer(list(r), list(h))


# ---------------------------------------------------------------- data
def load_manifest(path, limit):
    base = os.path.dirname(os.path.abspath(path))
    items = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            p = row["path"]
            items.append({
                "id": row.get("id") or p,
                "audio": p if os.path.isabs(p) else os.path.join(base, p),
                "text": row["text"],
                "dialect": row.get("dialect") or "unlabeled",
                "speaker": row.get("speaker", ""),
            })
    return items[:limit] if limit else items


def load_hf(args):
    from datasets import load_dataset, Audio
    ds = load_dataset(args.hf_dataset, args.hf_config, split=args.hf_split,
                      streaming=args.stream)
    if not args.stream:
        ds = ds.cast_column(args.audio_col, Audio(sampling_rate=16000))
        if args.filter_col and args.filter_values:
            keep = set(args.filter_values.split(","))
            ds = ds.filter(lambda x: str(x[args.filter_col]) in keep)
        if args.limit:
            ds = ds.shuffle(seed=0).select(range(min(args.limit, len(ds))))
    items = []
    for i, ex in enumerate(ds):
        if args.stream and args.filter_col and args.filter_values:
            if str(ex[args.filter_col]) not in set(args.filter_values.split(",")):
                continue
        a = ex[args.audio_col]
        items.append({
            "id": str(ex.get(args.id_col, i)) if args.id_col else str(i),
            "audio": {"array": a["array"], "sampling_rate": a["sampling_rate"]},
            "text": ex[args.text_col],
            "dialect": str(ex[args.dialect_col]) if args.dialect_col else "unlabeled",
            "speaker": str(ex.get(args.speaker_col, "")) if args.speaker_col else "",
        })
        if args.stream and args.limit and len(items) >= args.limit:
            break
    return items


def to_array16k(audio):
    """Return a mono float32 numpy array at 16 kHz."""
    import numpy as np
    if isinstance(audio, dict):
        arr, sr = np.asarray(audio["array"], dtype="float32"), audio["sampling_rate"]
    else:
        try:
            import soundfile as sf
            arr, sr = sf.read(audio, dtype="float32", always_2d=False)
        except Exception:
            import subprocess   # formats libsndfile can't read: decode with ffmpeg
            raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", audio,
                                  "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                                 check=True, capture_output=True).stdout
            return np.frombuffer(raw, dtype="float32").copy()
    if arr.ndim > 1:
        arr = arr.mean(axis=1)
    if sr != 16000:
        n = int(round(len(arr) * 16000 / sr))
        arr = np.interp(np.linspace(0, len(arr) - 1, n), np.arange(len(arr)), arr).astype("float32")
    return arr


# ---------------------------------------------------------------- systems
def run_whisper(size, items, device, compute_type, beam):
    from faster_whisper import WhisperModel
    model = WhisperModel(size, device=device, compute_type=compute_type)
    out = []
    for it in items:
        segs, _ = model.transcribe(to_array16k(it["audio"]), language="ar",
                                   beam_size=beam, vad_filter=False,
                                   condition_on_previous_text=False)
        out.append(" ".join(s.text.strip() for s in segs))
    return out


def run_hf(model_id, items, device):
    from transformers import pipeline
    dev = 0 if device == "cuda" else -1
    asr = pipeline("automatic-speech-recognition", model=model_id, device=dev,
                   chunk_length_s=30)
    kw = {}
    if "whisper" in model_id.lower():
        kw["generate_kwargs"] = {"language": "arabic", "task": "transcribe"}
    out = []
    for it in items:
        arr = to_array16k(it["audio"])
        out.append(asr({"raw": arr, "sampling_rate": 16000}, **kw)["text"])
    return out


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--manifest")
    src.add_argument("--hf-dataset")
    ap.add_argument("--hf-config")
    ap.add_argument("--hf-split", default="test")
    ap.add_argument("--stream", action="store_true", help="stream instead of downloading the split")
    ap.add_argument("--audio-col", default="audio")
    ap.add_argument("--text-col", default="text")
    ap.add_argument("--dialect-col")
    ap.add_argument("--speaker-col")
    ap.add_argument("--id-col")
    ap.add_argument("--filter-col", help="keep only rows whose column value is in --filter-values")
    ap.add_argument("--filter-values", help="comma-separated values to keep")
    ap.add_argument("--limit", type=int, default=150)
    ap.add_argument("--whisper", action="append", default=[])
    ap.add_argument("--hf-model", action="append", default=[])
    ap.add_argument("--device", default="auto", choices=["auto", "cpu", "cuda"])
    ap.add_argument("--beam", type=int, default=5)
    ap.add_argument("--out", default="results")
    args = ap.parse_args()

    if not args.whisper and not args.hf_model:
        ap.error("give at least one --whisper SIZE or --hf-model MODEL_ID")
    device = args.device
    if device == "auto":
        try:
            import ctranslate2
            device = "cuda" if ctranslate2.get_cuda_device_count() > 0 else "cpu"
        except Exception:
            device = "cpu"
    compute_type = "float16" if device == "cuda" else "int8"

    items = load_manifest(args.manifest, args.limit) if args.manifest else load_hf(args)
    print(f"{len(items)} clips, device={device}", file=sys.stderr)
    os.makedirs(args.out, exist_ok=True)

    refs = [normalize_arabic(it["text"]) for it in items]
    dialects = [it["dialect"] for it in items]
    results, hyp_rows = [], []
    systems = [("whisper-" + s, lambda s=s: run_whisper(s, items, device, compute_type, args.beam))
               for s in args.whisper]
    systems += [(m, lambda m=m: run_hf(m, items, device)) for m in args.hf_model]

    for name, fn in systems:
        t0 = time.time()
        raw = fn()
        secs = time.time() - t0
        hyps = [normalize_arabic(h) for h in raw]
        groups = defaultdict(list)
        for i, d in enumerate(dialects):
            groups[d].append(i)
        for d in sorted(groups) + ["ALL"]:
            idx = range(len(items)) if d == "ALL" else groups[d]
            w, c = score([refs[i] for i in idx], [hyps[i] for i in idx])
            results.append({"system": name, "dialect": d, "clips": len(idx),
                            "wer": round(w * 100, 1), "cer": round(c * 100, 1),
                            "seconds": round(secs, 1) if d == "ALL" else ""})
        for it, r, h, hr in zip(items, refs, hyps, raw):
            hyp_rows.append({"system": name, "id": it["id"], "dialect": it["dialect"],
                             "speaker": it["speaker"], "reference": r,
                             "hypothesis": h, "hypothesis_raw": hr})
        print(f"{name}: done in {secs:.0f}s", file=sys.stderr)

    with open(os.path.join(args.out, "results.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(results[0]))
        w.writeheader(); w.writerows(results)
    with open(os.path.join(args.out, "hypotheses.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hyp_rows[0]))
        w.writeheader(); w.writerows(hyp_rows)
    with open(os.path.join(args.out, "results.md"), "w", encoding="utf-8") as f:
        f.write("| System | Dialect | Clips | WER % | CER % |\n|---|---|---|---|---|\n")
        for r in results:
            f.write(f"| {r['system']} | {r['dialect']} | {r['clips']} | {r['wer']} | {r['cer']} |\n")
    print(open(os.path.join(args.out, "results.md"), encoding="utf-8").read())


if __name__ == "__main__":
    main()
