# Baseline Arabic dialect speech recognition test

`eval_asr.py` runs Whisper (and optionally any Hugging Face speech model) over an
Arabic test set and reports word error rate (WER) and character error rate (CER),
overall and per dialect.

Status (31 Dec 2026): first real baseline done. Whisper small scored 33.8% WER and
12.4% CER on 150 Syrian clips from GigaSpeechBench (mostly broadcast speech, much
of it close to MSA). Details, per-gender scores and how to rebuild the clip list are in
`results/whisper-small_gigaspeechbench-syr150/NOTES.md`.

## Scoring

Before scoring, references and hypotheses are normalized the same way:
diacritics and tatweel removed, آ أ إ ٱ → ا, ى → ي, ة → ه, ؤ → و, ئ → ي,
Arabic-Indic digits → 0-9, punctuation dropped. WER and CER are corpus-level
(jiwer), per dialect and overall. `hypotheses.csv` keeps every reference and
hypothesis so dialect-specific errors (ق/ء, ج, هلق vs الآن) can be reviewed.

## Setup

```
python3 -m venv venv && . venv/bin/activate
pip install -r requirements.txt
# for --hf-model: pip install torch transformers
```

Needs ffmpeg for audio formats other than wav/flac/ogg/mp3.

## Run on your own recordings

Make a CSV (paths relative to the CSV):

```
path,text,dialect,speaker
audio/dam_001.wav,شو بدك تاكل اليوم,Damascene,dam_s01
audio/alp_001.wav,...,Aleppine,alp_s01
```

Dialect labels used in the plan: Damascene, Aleppine, Coastal, Central,
Southern, Eastern, MSA.

```
python eval_asr.py --manifest test.csv --whisper small --whisper large-v3 --out results
```

## Run on a Hugging Face dataset

```
python eval_asr.py --hf-dataset DATASET --hf-config CONFIG --hf-split test \
  --text-col TEXT_COLUMN --dialect-col DIALECT_COLUMN --speaker-col SPEAKER_COLUMN \
  --filter-col DIALECT_COLUMN --filter-values "Levantine,Syria" \
  --limit 200 --stream --whisper large-v3 --hf-model ARABIC_MODEL_ID --out results
```

Column names differ by dataset; check the dataset card first.

## Hardware

- CPU only (4 cores), estimate not measured: Whisper small is practical for ~150 clips;
  large-v3 is impractical beyond a handful of clips.
- One GPU with 10 GB+ memory (e.g. T4, L4, A10): Whisper large-v3 in float16
  handles a 200-clip test set in minutes. Use `--device cuda`.

## Candidate test sets (not checked: Hugging Face was unreachable)

Check the license and whether the dataset needs sign-in or accepting terms
before use.

- Common Voice Arabic (Mozilla): CC0, has some dialect accent labels.
  Downloads now go through Mozilla and need an account.
- MASC (Massive Arabic Speech Corpus): YouTube speech with country/dialect
  tags, including Syria and Levant.
- Casablanca (UBC-NLP): dialect speech with transcripts, includes Jordanian
  and Palestinian (Levantine).
- FLEURS `ar_eg` (Google): CC-BY-4.0, read speech, Egyptian rather than
  Levantine; useful only as a sanity check.

None of these is Syrian-specific enough to score the six Syrian groups
separately. That needs the planned collection of 10-20 consented speakers
per dialect, with a held-out test split by speaker.

## Files

- `eval_asr.py`: the test script
- `requirements.txt`: pinned packages (tested on Python 3.13)
- `results/`: written by each run (results.csv, results.md, hypotheses.csv)
