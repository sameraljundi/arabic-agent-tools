# Syria tourism questions data set (rebuilt in the cloud, 2026-12-31)

Built from scratch on 2026-12-31 between 21:21 and 22:00 UTC. The earlier Mac run (repo syria-tourism-model, data/questions) was not reachable, so nothing here is copied from it.

## Files
- `data/questions.jsonl`: **2,922** deduplicated real traveler questions and search phrases. Each has text, lang, source_url, source_name, source_type, found_via, collected_at, category, places (place ids), raw_file and id.
- `data/canonical_qa.jsonl`: **147** canonical questions with short English and Arabic answers, plus source_url, checked_at and status. 125 are confirmed and **22 are unconfirmed**, with conflicts explained in `notes`.
- `data/categories.yaml`: the 18 categories, each with a description and the multilingual keywords used to assign it.
- `data/places.yaml`: 50 places (cities, heritage sites, borders, airports) with English and Arabic names, aliases in several languages, and exclusions for ambiguous names.
- `data/risk_rules.yaml`: how the assistant should answer risky questions (advisories first, date every fact, landmines, expatriates, strict place matching).
- `data/sources.jsonl`: 190 source domains with question and answer counts and an example URL.
- `raw/*.jsonl`: the original collected files, before deduplication and categorizing.
- `scripts/categorize.py`: merges, dedupes and categorizes `raw/` into `data/questions.jsonl`. Run it with `python3 -I scripts/categorize.py <this folder>`.
- `scripts/report.py`: rebuilds `data/sources.jsonl` and prints the count tables below.

## Counts by category and language (questions.jsonl)
| category | total | en | ar | fr | es | ru | de | it | tr | pt | fa | nl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| general | 525 | 150 | 85 | 85 | 49 | 58 | 28 | 33 | 16 | 14 | 3 | 4 |
| places | 367 | 96 | 177 | 23 | 15 | 9 | 8 | 15 | 3 | 7 | 3 | 11 |
| transport | 355 | 87 | 173 | 60 | 6 | 10 | 3 | 4 | 6 | 2 | 3 | 1 |
| entry_visa | 261 | 100 | 33 | 58 | 17 | 18 | 10 | 2 | 22 | 1 | 0 | 0 |
| activities | 231 | 63 | 71 | 47 | 11 | 0 | 3 | 13 | 14 | 5 | 4 | 0 |
| money | 218 | 86 | 58 | 20 | 30 | 3 | 2 | 1 | 5 | 12 | 1 | 0 |
| planning | 212 | 61 | 43 | 61 | 16 | 2 | 7 | 13 | 0 | 2 | 6 | 1 |
| safety | 211 | 114 | 7 | 6 | 45 | 6 | 18 | 3 | 2 | 10 | 0 | 0 |
| borders | 180 | 84 | 49 | 37 | 7 | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| stay | 136 | 53 | 31 | 29 | 6 | 2 | 7 | 2 | 2 | 2 | 1 | 1 |
| culture | 89 | 30 | 48 | 4 | 1 | 1 | 1 | 3 | 0 | 1 | 0 | 0 |
| expatriates | 39 | 2 | 33 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| food | 38 | 23 | 10 | 1 | 1 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| internet_power | 28 | 21 | 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| law_customs | 19 | 4 | 8 | 3 | 0 | 0 | 2 | 0 | 2 | 0 | 0 | 0 |
| health | 12 | 7 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| out_of_scope | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Language totals: en 982, ar 832, fr 437, es 206, ru 112, de 94, it 91, tr 73, pt 56, fa 21, nl 18.
Source types: blog 1,113, forum 1,053, search_phrase 243 (search-result titles), faq 235, guide 130, qa 98, news 50.
Questions linked to at least one place: 1,105. Top places: Damascus 564, Aleppo 214, Palmyra 68, Latakia 42, Hama 38, Krak des Chevaliers 33, Bosra 30.

Canonical answers per category: about 8 to 10 each (places 9, planning 9, safety 9, general 8, transport 8, entry_visa 10, food 9, money 9, stay 8, borders 8, culture 8, activities 8, health 8, internet_power 8, law_customs 8, expatriates 8, danger_nature 8, out_of_scope 4).

## Matching rules (fixes for the earlier run's mistakes)
- Each question gets one category, taken from the first match in a priority order: out_of_scope, expatriates, borders, entry_visa, safety, danger_nature, money, internet_power, transport, stay, food, health, law_customs, culture, activities, planning. If nothing matches, it becomes `places` when a place is named, otherwise `general`.
- Latin keywords match only at word starts, with short suffixes allowed only for longer words, so "tour" doesn't match "tourism". Place names must match the whole word (an optional plural or 's is allowed).
- Arabic keywords match only as whole tokens, with prefixes و ف ب ل ك ال and a few suffixes. Hamza, alif, ta marbuta and ya are normalized first. There is no substring matching.
- Ambiguous places have exclusions: Palmyra (NJ, PA, NY, the atoll and so on), Damascus (VA, MD), Mari (needs "Tell Hariri" or similar context) and Baniyas (not Golan/Israel). "بلاد الشام" and "Fly Sham" don't count as Damascus.

## Known gaps and caveats
- **Arabic is thin on real traveler posts.** 742 of the 832 Arabic lines are FAQ headings from one travel blog (rahhal.wego.com), and many follow templates (e.g. "flight price from X to Damascus"). Arabic Quora, hawamer and Arabic forums blocked automated reading.
- **Blocked sources:** Reddit, travel.stackexchange.com, Google/DuckDuckGo search suggestions and several forums could not be reached from this cloud session, so there are no real autocomplete phrases. The `search_phrase` items are search-result titles.
- **Old questions:** many TripAdvisor and voyageforum thread titles date from 2007 to 2011, before the war. There is no date field to separate them yet.
- **Near-duplicates:** audiala.com asks the same 8-question FAQ in 6 languages, and Take Your Backpack uses one template for each site.
- **Category quality:** about 18% of questions are `general`. Some are short follow-ups that only make sense inside their thread ("Is this do-able?", "What to see?"). Health, law_customs and out_of_scope have few items, and out_of_scope has almost no real examples. Russian and other inflected place names (e.g. Дамаске) are not linked because place matching is exact.
- **Canonical answers:** visa fees come from a tour operator's July 2025 schedule. Prices in SYP don't say whether they are old or new pounds. Military service for returning men is unconfirmed. The US State Dept page wouldn't load and is cited only through news. Facts change fast, so re-check before use.
- **Still missing:** real autocomplete phrases, Reddit and Stack Exchange questions, Arabic forum posts, a date per question, a manual review of the `general` bucket, and more health, law_customs and out_of_scope examples.

## The earlier Mac set
The earlier, larger set (5,779 questions in 19 categories, in the folder syria-tourism-model) is still only on Khalid's Mac and is not in Git. This folder holds the cloud rebuild described above.
