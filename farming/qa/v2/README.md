# Syrian farming Q&A — batch v2 (draft)

Built 2026-12-31. A draft that needs review by an agronomist and a vet before anyone relies on it.

Questions are in Syrian dialect, written by Claude from the content of each source (none are real farmer messages; where a source had host questions, that is noted in `question_origin`). Answers are in simple Modern Standard Arabic and use only what the cited page said, plus marked general safety advice. Pesticide doses and vet treatments are not given: answers point to the product label and the local extension unit or vet.

Files: `syrian_farming_qa_v2.jsonl`, `syrian_farming_qa_v2.csv` (UTF-8 with BOM for Excel), `syrian_farming_qa_v2.md`.

How sources were read: each cited page was fetched whole (not a search snippet) and read through a web-reading tool that summarises the page, so a figure in an answer could still carry a reading error. Numbers that were uncertain in the source (radio transcripts with transcription errors) are marked low confidence or left out.

Self-review done on 2026-12-31: every answer was checked against its source; pesticide brand names and doses from the sources were removed and replaced with "follow the label and ask the extension unit"; one restricted insecticide named by a source is not named; safety warnings were added for phosphine fumigation, underground grain pits, closed cisterns, raw milk, aborted lambs, wild mushrooms and drinking harvested rainwater.

## Counts

Total entries: 71 (all 71 cite at least one page that was read in full)

Audience: farmer 65, citizen 6

Safety-critical: 20 · Time-sensitive: 7

### By topic

- حصاد المياه والجفاف: 12
- ما بعد الحصاد والتخزين: 8
- آفات الزيتون: 7
- أمراض الماشية: 7
- أمراض القمح: 6
- أمراض البطاطا: 4
- محاصيل نقدية: الزعفران: 4
- محاصيل نقدية: اليانسون والكمون: 4
- آفات البطاطا: 3
- آفات النخيل: 3
- البيوت المحمية والصقيع: 3
- محاصيل بديلة: 3
- آفات القمح: 2
- الحرائق الزراعية: 2
- سلامة الغذاء: 1
- المراعي والبادية: 1
- التسويق والأسعار: 1

### Sources read and how many entries use each

- 16 — https://agricultural-voices.sussex.ac.uk/wp-content/uploads/2021/05/Episode-7.pdf
- 12 — https://www.pseau.org/outils/ouvrages/mercy_corps_ocha_water_harvesting_interventions_catalogue_for_syria_ar_2024.pdf
- 11 — https://agricultural-voices.sussex.ac.uk/wp-content/uploads/2021/05/Episode-1.pdf
- 6 — https://wikifarmer.com/library/ar/article/%D9%85%D8%AD%D8%B5%D9%88%D9%84-%D8%A7%D9%84%D9%82%D9%85%D8%AD-%D8%AD%D8%B5%D8%A7%D8%AF-%D8%A7%D9%84%D9%82%D9%85%D8%AD-%D8%AA%D8%AE%D8%B2%D9%8A%D9%86-%D8%A7%D9%84%D9%82%D9%85%D8%AD
- 4 — https://pngoportal.org//uploads/wp/2020/07/مكافحة-ذبابة-ثمار-الزيتون-نشرة1.pdf
- 4 — https://www.fao.org/3/t1838e/T1838E12.HTM
- 4 — https://rr-middleeast.woah.org/app/uploads/2021/05/ar-brucellosis.pdf
- 3 — https://sana.sy/governorates/hama/2279323/
- 3 — https://mel.cgiar.org/reporting/download/hash/nL9WkxLf
- 3 — https://sana.sy/locals/2365436/
- 3 — https://www.fao.org/newsroom/detail/Emergency-cattle-vaccination-campaign-underway-along-Syria-Lebanon-border/en
- 3 — https://www.syria.tv/%D9%85%D8%AF%D9%8A%D8%B1%D9%8A%D8%A9-%D8%B2%D8%B1%D8%A7%D8%B9%D8%A9-%D8%B7%D8%B1%D8%B7%D9%88%D8%B3-%D8%AA%D8%B4%D8%AC%D8%B9-%D8%B9%D9%84%D9%89-%D8%B2%D8%B1%D8%A7%D8%B9%D8%A9-%D8%A7%D9%84%D8%B2%D8%B9%D9%81%D8%B1%D8%A7%D9%86-%D9%88%D8%AA%D9%88%D8%B6%D8%AD-%D8%AF%D9%84%D9%8A%D9%84-%D9%86%D8%AC%D8%A7%D8%AD%D9%87
- 2 — https://sana.sy/governorates/2503752/
- 2 — https://www.fao.org/emergencies/resources-repository/news/detail/Syrian-Arab-Republic-FAO-supports-the-global-animal-health-campaign-to-eradicate-peste-des-petits-ruminants-/en
- 1 — https://sana.sy/locals/2503290/

## Tried and failed (counted as tried, not worked around)

- Syrian Ministry of Agriculture PDF on wheat rust (moaar.gov.sy): server error again.
- x.com/murad_k_mustafa: X refuses automated reading (robots rule). Not signed in.
- sabq.org wheat storage article: site error.
- enabbaladi.net: not tried, since it returned 403 in the earlier run.
- FAO Arabic wheat rust page loaded but had no symptoms or farmer advice.

## Known gaps

- No real farmer question wording found: the public Syrian sources read were extension notes and a radio show with host questions only.
- Regional coverage is still thin for Hauran, Ghab and the Coast beyond frost and saffron; the palm entries borrow an Iraqi guide.
- No vaccination calendar with dates: no Syrian or neighbouring official calendar was read in full. Entries point to the vet services.
- Greenhouse coverage is limited to frost protection.
- Prices from the 2021 radio episode were left out as outdated.
