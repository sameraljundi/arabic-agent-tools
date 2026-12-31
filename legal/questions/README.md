# Real Syrian legal questions (collected 31 Dec 2026)

`real_questions.jsonl` holds 93 legal questions in two clearly separated groups:

| Group | Count | What it is |
|---|---|---|
| Real people's questions | 42 | Posted by individuals on public Q&A sites and forums. `source_type` is `public_qa_site`, `legal_forum` or `social_media`. |
| Organisation FAQs | 51 | Questions written by UNHCR Help pages and a Berlin government FAQ to reflect what Syrians commonly ask. Not individual askers. `source_type` is `ngo_faq` or `government_faq`, `authenticity` is `faq_written_by_organisation`. |

Use only the first group where "asked by a real person" matters (for example to replace or check the 222 written or report-derived questions in the main set).

## Fields
- `id`: rq-001 ... rq-093
- `question_original`: text in the original language
- `language`: ar, fr, de, en
- `question_en`: English translation (my own; for French/German excerpts the bracketed part summarises context the excerpt leaves out)
- `topic`: marriage_divorce, custody, inheritance, property_housing, nationality, civil_status (documents and registration), travel_passports, residency_abroad, labour, other_civil, criminal_victim
- `country_context`: where the asker is or which legal system the question involves
- `source_name`, `source_type`, `source_url`, `date` (as shown on the page; forum dates given only as "x years ago" are converted to an approximate year)
- `authenticity`: `verbatim_full` (whole question body copied), `verbatim_excerpt` (the asker's own question sentence copied, `[…]` marks omitted context), `faq_written_by_organisation`
- `asker`: syrian, non_syrian_partner (for example a French spouse asking about a Syrian partner), unclear, n/a
- `pii_removed`: true where a name was replaced with `[الاسم محذوف]`

## Sources and how they were used
- **Legal Advice Middle East (legaladviceme.com)**, 34 questions. Free public Q&A where people ask lawyers; askers are anonymous. I took every question tagged Syria plus Syria-related hits from the site's own search (سوري، سورية، سوريا), and kept those asked by or about Syrians in Syria, UAE, Turkey, Jordan, Lebanon, France and Saudi Arabia. Full question bodies were copied from the site's listing pages. Titles on this site are written by editors, so only the body is used. The "س:" prefix the site adds is dropped.
- **Alexia.fr**, 7 questions (French). Public legal forum. Mostly French partners of Syrians asking about marriage, recognition and residence; one Syrian refugee in France. Only the asker's question sentence is verbatim (excerpt), because the page reader limits quote length.
- **JustAnswer.de**, 1 question (German), a German-Syrian dual national about family reunification.
- **Reddit r/Syria**, 1 question (English), read through a public read-only mirror.
- **UNHCR Help Türkiye** (Arabic), **UNHCR Help Lebanon** (English), **UNHCR Help Germany** (English) FAQ pages and the **berlin.de "FAQ Syrien" PDF** (German) for the FAQ group.

## Method and limits
- Only publicly readable pages; no sign-ins. Personal names and other identifying details were removed; no phone numbers or emails appear.
- Questions not asked by or about Syrians (for example a Pakistani man marrying a Syrian refugee, a Turkish user asking how to report a Syrian) were left out.
- Gaps: no real questions found on **military service**, and only one each on **inheritance** and labour. Real questions in Kurdish, Turkish or Syrian dialect were not found on reachable sites. Facebook groups, where most Syrian legal questions are asked, are not publicly readable. Several Arabic legal sites (mohamah.net, Enab Baladi's "استشارة قانونية" column) turned out to publish lawyer articles, not readers' questions.
- legaladviceme questions date from 2018 to 2024, so some reflect the pre-December-2024 situation in Syria.
