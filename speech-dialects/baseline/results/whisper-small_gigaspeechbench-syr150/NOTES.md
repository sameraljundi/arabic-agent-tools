# Whisper small on 150 Syrian clips (31 Dec 2026)

- Test set: GigaSpeechBench (speechcolab/GigaSpeechBench), Low-Resource-Languages SYR test, shard 00000 (126 recordings). CC BY 4.0.
- Sample: 150 segments of 2-30 s from 94 recordings (at most 2 per recording, seed 0), 23.1 min of audio. Fillers marked with "#" and tags like [cough] removed from references.
- System: faster-whisper "small", int8 on CPU (4 cores), beam 5, language forced to Arabic. 497 s for the 150 clips.
- Scores (after the script's Arabic normalization):
  - All 150: WER 33.8%, CER 12.4%
  - Male speakers (128 clips): WER 34.6%, CER 12.8%
  - Female speakers (22 clips): WER 27.7%, CER 9.6%
- Caveat: GigaSpeechBench SYR is mostly broadcast speech (news, interviews), much of it close to MSA, and has no region labels, so these numbers do not separate Damascene, Aleppine and other Syrian groups. Worst clips are colloquial street speech.
- Rebuild: python make_gsb_manifest.py <extracted shard dir> <out dir> 150, then eval_asr.py --manifest <out dir>/manifest.csv --whisper small.
- Jais-ASR (IFM/Jais-ASR) not run: about 11.5 GB of weights, too big for this 4-core, 15 GB machine.
