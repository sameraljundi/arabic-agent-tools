# Syrian farming AI: datasets and organisations landscape

Built 2027-01-01. A map of data that could train or test the Syrian farming assistant, the groups working on Syrian farming worldwide, and reference material for reviewers on the review site.

Everything here comes from web pages that were actually read; each row names its source page. Nobody was contacted and no site was signed in to. Organisation names only, no private individuals.

## Files

| File | What it holds |
|---|---|
| `datasets_catalogue.csv / .jsonl / .md` | 225 datasets and document collections: what is in each, size, format, licence, whether commercial reuse and redistribution are allowed, Syria relevance, quality notes, how it could train or test the AI |
| `organisations_map.csv / .jsonl / .md` | 221 organisations, projects and initiatives: what they do in Syrian farming, what data or publications they have, whether public, public contact or partnership page, and `found_via` (the page that led to them, so link chains can be traced) |
| `reviewer_reference_shelf.csv / .jsonl / .md` | 42 references reviewers can check answers against: pesticide rules and hazard lists, crop calendars, irrigation and fertiliser guides, animal disease cards, food safety standards, poisoning guidance |
| `remote_sensing_guide.md` | A practical pipeline for mapping Syrian fields and lost trees with free satellite data (Sentinel-2, Sentinel-1, Landsat, Hansen tree-cover loss, fire data) |

CSV files are UTF-8 with BOM so they open cleanly in Excel. The CSVs use `;` inside a cell to separate several links.

Research ran in batches (column `found_in_batch`): core data hubs; HDX and remote sensing; Lebanon, Jordan, Turkey and regional bodies; Arabic text corpora; link-following from the strongest organisations.

## The big picture

- **No Syria-specific Arabic farmer Q&A dataset exists anywhere we could find.** The Arabic agriculture Q&A that exists is machine-translated (mostly from Indian and Ugandan content) or Egyptian. This project's own Q&A collection is already ahead of what is public.
- **The Arabic value sits in documents, not datasets:** extension guides, journals and bulletins in PDF. Most have no stated licence or a non-commercial one, so they suit retrieval and Q&A generation after permission, and the licence column matters.
- **Licences:** 58 of 225 entries clearly allow commercial reuse, 25 clearly don't, 142 are unclear. Treat unclear as "ask the publisher first" before training a model that may be used commercially.
- **Syrian official data is hard to reach:** the Ministry of Agriculture site, HDX and Zenodo were blocked from the research sandbox. Entries for them rest on listings or search results and say so. They are worth opening from a normal computer.

## Top 10 datasets

1. **ICARDA Arabic technical bulletins and farmer guides (MEL and CGSpace repositories).** Arabic extension material written for Syria and dry areas. Several older guides (faba bean pests, broomrape, seed production) are CC BY-SA 4.0, which allows commercial reuse. Best base for a retrieval corpus and for generating Arabic Q&A.
2. **Lebanon Ministry of Agriculture farmer guides.** 32 Arabic guides (wheat, potato, tomato, cucumber, citrus, apple, grape, olive oil, Sunn pest, Tuta absoluta, red palm weevil, Xylella, safe pesticide use) plus 15 videos, in Levantine crop vocabulary. Licence not stated, so ask.
3. **Arab Society for Plant Protection.** The Arab Journal of Plant Protection archive (1983 to 2026), 14 Arabic pest brochures, and a dictionary of about 10,000 plant-protection terms. The best source for standard Arabic pest names. Access terms unclear.
4. **Pesticide lookups for safety guardrails.** Lebanon's registered-pesticide database (crop, pest, active ingredient, dose, pre-harvest interval, toxicity class, in Arabic) with its permitted and banned lists, plus Syria's pesticide Resolution 191/T of 2025 and the international banned lists (Rotterdam, Stockholm, WHO hazard classes, PAN highly hazardous list).
5. **Open-licence Arabic agricultural journals.** 28 Arabic/English journals in DOAJ, mostly CC BY, and about 22 agriculture journals on Iraq's journal platform (CC BY 4.0), including the Iraqi Journal of Agricultural Sciences. The cleanest-licensed Arabic agronomy text for training.
6. **Syrian university journals.** Damascus University agricultural sciences, Latakia (Tishreen) biological sciences and Al-Baath (Homs) series: Syrian field-trial results in Arabic. CC BY-NC-SA, so non-commercial use unless permission is given.
7. **REACH wheat and barley assessments, northeast Syria (2024).** Problems reported by 1,220 and 986 farmers (diseases, inputs, irrigation, coping). Real Syrian farmer problems for writing realistic test questions.
8. **FAO GIEWS and FAOSTAT with FEWS NET crop data.** GIEWS briefs and Earth Observation indicators (Agricultural Stress Index, vegetation health, CSV), FAOSTAT national series since 1961 (CC BY 4.0), and FEWS NET's copies of Ministry figures down to sub-district. For numeric grounding and catching made-up statistics.
9. **EPPO Syria pest list and AGROVOC Arabic.** 170 pests recorded for Syria (CSV, open with attribution) and the FAO agricultural thesaurus with Arabic labels (CC BY IGO 3.0). For normalising names and checking whether a pest occurs in Syria.
10. **Satellite layers for fields and trees.** Sentinel-2 (10 m, every 5 days), Hansen tree-cover loss (about 26,600 ha lost in Syria 2000 to 2021, over half in Latakia), the Syria-wide cropland maps (Li et al. 2022, pre-war to 2019), IrrEM irrigated-land maps 2000 to 2025, and the Lund University land-use maps 2000 to 2016 (CC BY 4.0). See `remote_sensing_guide.md`.

Worth knowing too: the English-Arabic agriculture QA pairs on Hugging Face (22,600 rows, Apache-2.0, machine-translated with errors, fine-tuning start only, not for testing); AraDiCE Levantine ArabicMMLU for testing Syrian dialect understanding (non-commercial); olive disease image sets from Turkey and Roboflow (the Roboflow one is CC BY 4.0); Jordan's FAO "Ma' Al Muzare'" app, whose expert-to-farmer forum would be rare real farmer Q&A if FAO and Jordan's NARC will share it.

## Top 10 organisations to approach

1. **Agricultural Voices Syria (University of Sussex) with Syrian Academic Expertise and Cara.** The closest existing project: Arabic podcasts and videos made with NW Syria farmers, 5,000+ farmers reached, a centre in Azaz and a network of Syrian agronomists who could review answers.
2. **RaySat.** A Syrian platform that turns satellite images into irrigation advice, reporting over 10,000 users. The nearest comparable product and a natural partner.
3. **FAO (Syria office, Near East regional office and Digital Services).** Farmer Field School curricula, extension reform work with the Ministry, and the Jordan and Iraq farmer apps. The main route to official buy-in.
4. **ICARDA.** Decades of Syrian trial data, Arabic guides and open repositories; now rebuilding Syria's seed system with GCSAR and the seed multiplication body.
5. **ACSAD (Damascus).** Arabic-first dryland literature (journal, atlases, a camel encyclopedia, seed guides) and research stations across Syria.
6. **CIHEAM Bari.** The AgriSyria pest app, a new five-year agreement with the Syrian Ministry of Agriculture (July 2026) starting with an olive and wheat project, and a 13-chapter volume on Syria's olive oil sector.
7. **Arab Society for Plant Protection.** The Arabic pest vocabulary and content in the region, and a pool of plant protection experts for the review site.
8. **REACH / IMPACT Initiatives and iMMAP.** Structured farmer survey data and satellite crop estimates by sub-district: the best ready-made data partners.
9. **Whole of Syria Food Security and Agriculture Sector, with the NW Syria Agricultural Technical Working Group.** One gateway to 90+ agriculture NGOs and their technical guidelines.
10. **People in Need (Czech).** Long-running field agriculture work in Syria (seed and irrigation support, soil surveys, climate resilience), EU and Czech funded; a strong pilot partner.

Close behind: Aga Khan Foundation Syria (about 12,000 farmers, Syria's first private olive growers association and a licensed veterinary lab); Syrian university agriculture faculties (Damascus, Latakia, Aleppo, Idlib) as reviewer pools; Lebanon's Ministry of Agriculture and Jordan's NARC; the Pistachio Research Institute in Gaziantep, about 60 km from Aleppo; IRC's farmer seed network with WhatsApp advice in NE Syria; Lund University and AUB's AgHive lab for remote sensing; donors such as the Syria Recovery Trust Fund, GIZ, KSrelief and Italy's AICS.

## Weak spots and what to check

- HDX, Zenodo, the Syrian Ministry of Agriculture site, LARI, NARC's and Jordan's ministry sites and several Turkish institute pages could not be opened from the research environment. Their entries are marked.
- Some organisation entries rest only on a cluster member list or a news article; the `verification` column shows what was checked for the weakest ones. Big Heart Foundation, Seeds of Hope and the Syrian Foundation for Regenerative Agriculture were not confirmed on pages of their own.
- Figures (user counts, areas, dates) are as the source pages stated them and may have changed.
- Licences were read from pages, not from a lawyer. Check before commercial training or redistribution.
