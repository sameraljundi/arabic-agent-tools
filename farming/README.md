# Syrian farming AI

Gives farmers advice in Syrian dialect. Its own content: 352 reviewed Q&A across 23 topics (63 safety-critical), crop calendars, pest and disease guide, pesticide and fertiliser register, plant disease photos, irrigation and price data, and safety rules.

See "Syrian farming AI: its own content" in the [toolkit plan](../docs/shared-agent-toolkit-plan.md) for the full content list and status.

**Where things are now:** the syria-agri-ai folder on your Mac.

## What's in this folder

| Folder | What it holds |
| --- | --- |
| `qa/v2/` | Batch v2 of the Syrian farming Q&A: 71 entries in Syrian dialect with Modern Standard Arabic answers, each citing its source, as JSONL, CSV and Markdown. `README.md` explains the fields, sources and counts. |
| `crop_cards/` | Planting cards for crops and trees grown in Syria (v1 draft, growing): where each grows best by governorate and stability zone, when and how to plant, water, pests and diseases linked to the Q&A ids, harvest, storage, and photos located in Syria. Every fact cites its source. `README.md` lists the sources and counts. Needs agronomist review. |
| `qa/v3/` | The same 71 Q&A entries with located, openly licensed pictures where a picture helps: 13 entries with local photos and 8 disease entries with labelled photos from elsewhere, why the others have none, and links to related crop cards. |
| `qa/v3_1/` | v3 with three corrected answers (phosphine fumigation time, chlorine contact time, oyster mushroom temperatures), each with a new source. The review site imports this version. |
| `images/` | Syria farming image bank: 7,853 located photos (Syria and the Syrian Golan) of 511 crops, pests and diseases from iNaturalist's open data, 11,114 from neighbouring countries, plus 62 Wikimedia Commons photos of farming in Syria, the datasets checked and leads that need permission. |
| `landscape/` | Map of what's out there: 225 datasets and document collections that could train or test the AI (with licence, size and Syria relevance for each), 221 organisations and projects worldwide working on Syrian farming (with how each was found), a reviewer reference shelf of 42 sources, and a guide to mapping fields and lost trees with free satellite data. `README.md` has the top 10 datasets and organisations. |
| `review_site/` | The expert review site: a small FastAPI app where agronomists and vets approve, edit or reject each Q&A entry, with an API for agents. `README.md` explains how to run and deploy it. Live at https://farming-qa-review.onrender.com (reviewers need an invite code). Reviewers judge answers, each picture, and each crop-card fact separately. |

**The v2 Q&A batch and the crop cards are drafts.** No agronomist or vet has reviewed it yet, so nobody should rely on it for farming or animal health decisions until it has been through the review site.

These files were added from the syrian-farming channel on Jan 1, 2027. This repo is now the main copy.
