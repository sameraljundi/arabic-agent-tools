# Syrian legal AI

Answers questions on Syrian law, citing the article. Its own content: law corpus with in-force and repeal dates, court rulings with names removed, law graph, entity schema, 241 test questions, a Syrian legal benchmark, and citation and referral rules.

See "Syrian legal AI: its own content" in the [toolkit plan](../docs/shared-agent-toolkit-plan.md) for the full content list and status.

**Where things are now:** syrian-legal-ai on Vercel; syria-law-service and syrian-legal-orchestrator on Render; the question file is on your computer.

## What's in this folder

| Folder | What it holds |
| --- | --- |
| `benchmark/` | `design.md`: draft design of SyLaw-Bench, the Syrian law benchmark (dated items, versioned citations, grading). `related_work.md`: survey of the legal benchmarks the design learns from. |
| `questions/` | `real_questions.jsonl`: 93 Syrian legal questions, 42 asked by real people on public sites and 51 from organisation FAQs, with English translations and sources. `README.md` explains the fields and how they were collected. |
| `missing-laws/` | Arabic texts of laws missing from the legal database (Civil Status Law 13/2021, Rent Law 20/2015 consolidated, Law 33/2017, Law 4/2019 partial, the 2025 Constitutional Declaration and the 29 January 2025 statement). `INDEX.md` lists each law, its status and its source. |

**The law texts are not Official Gazette copies.** They come from newspapers, a private legal platform and Wikisource, because no official legislation site could be reached when they were collected. Sources and caveats for each file are in [missing-laws/INDEX.md](missing-laws/INDEX.md). Check against the Gazette before treating any text as authoritative.

These files were added from the syrian-legal-ai channel on Dec 31, 2026. This repo is now the main copy.
