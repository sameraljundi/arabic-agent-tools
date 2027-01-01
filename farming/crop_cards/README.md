# Syrian crop and tree planting cards — v1 (draft)

Built 2026-12-31 to 2027-01-01. **A draft that needs review by an agronomist before anyone relies on it.**

One card per crop or tree grown in Syria: where it grows best (governorates and agricultural stability zones 1–5), soil and water needs, varieties, planting time and method, propagation and spacing for trees, water and fertiliser in general terms, main pests and diseases (linked to the Q&A entries in `../v2/` by id), harvest and storage, a short Syrian-dialect summary, and located photos.

Text is in simple Modern Standard Arabic. No pesticide brands or doses are given: cards point to the product label and the local extension unit.

## Files

- `syrian_crop_cards_v1.jsonl` — full cards, one JSON object per line, every fact with its source ids, source types, confidence and a `review` flag.
- `syrian_crop_cards_v1.csv` — one row per card, sections joined with ` | ` (UTF-8 with BOM for Excel).
- `syrian_crop_cards_v1.md` — readable version.
- `src/` — `cards/*.json` (hand-written cards), `sources.json` (source registry), `build.py` (validates and builds), `make_readme.py`.

## Counts

- Cards: 15 (field_crop 9, fruit_tree 6)
- Facts: 185, of which 10 are flagged for a reviewer check
- Cards with a photo: 8 (first photo located in Syria: 8)
- Sources cited: 42 (each page was fetched whole, not a search snippet, and read through a summarising web reader, so a figure could still carry a reading error; a few long PDFs were read to about their first 100,000 characters)

Cards: Wheat (القمح), Barley (الشعير), Lentil (العدس), Chickpea (الحمص), Potato (البطاطا), Tomato (البندورة), Cotton (القطن), Cucumber (الخيار), Cumin (الكمون), Olive (الزيتون), Pistachio (الفستق الحلبي), Grape (العنب), Pomegranate (الرمان), Citrus (orange, mandarin, lemon) (الحمضيات), Apple (التفاح)

## How facts are marked

Each fact carries `src` (source ids), `source_types`, `conf` (high/medium/low) and `review`. Source types: `syria_official`, `syria_research`, `syria_news`, `intl_org`, `neighbour_country` (Jordan, Lebanon, Iraq, Palestine guidance — labelled in the Arabic text as إرشاد أردني etc.), `general_guide` (non-Syrian general guides), `local_farmer_knowledge` (public posts or reports of local practice, written as general know-how with no names; always `review: true` and never high confidence). Facts from a neighbouring country are written as such in the Arabic text so a reader knows they may need local adjustment.

## Photos

Photos come from GBIF records filtered to country = Syria with coordinates (iNaturalist research-grade observations, Pl@ntNet observations, and herbarium specimens). Each image records its URL, record page, licence, creator, latitude/longitude, place, how the location is known, date and a `location_badge` (`from_syria` / `not_from_syria` / `location_unknown`). Coordinates are copied from the record, never inferred. Licences vary: CC0, CC BY, CC BY-SA, and some CC BY-NC or CC BY-NC-ND (non-commercial only) — check the licence before any commercial use. `visual_check: not_done` means nobody has yet looked at the picture to confirm it shows the crop well; reviewers should do that.

## Tried and could not read (counted as tried, not worked around)

- Syrian Ministry of Agriculture PDFs on moaar.gov.sy (wheat variety guide, production plan): the site is unreachable from the build environment.
- Food Security Cluster agricultural calendar for 15 and 28 major crops in NW Syria (fscluster.org): the site refused the request.
- FAO Syria crisis crop calendar PDF: readable only as a crop list, without months.

## Sources

- `acsad_chickpea_qardaha_2025` — The Effect of Different Levels of Organic Fertilization and Plant Density on the Growth and Yield of Winter Chickpea in the Qardaha Region — Arab Journal for Arid Environments 18(2), ACSAD; Latakia University authors 2025 [syria_research] https://acsad.org/wp-content/uploads/2025/12/J523.pdf (cards: cc-chickpea)
- `acsad_cotton_hasaka_2020` — تأثير موعد الزراعة وعملية التطويش في بعض الصفات الشكلية والإنتاجية لمحصول القطن في ظروف منطقة الاستقرار الأولى لمحافظة الحسكة — Arab Journal for Arid Environments 13(1), ACSAD; Al-Furat University author 2020 [syria_research] https://acsad.org/wp-content/uploads/2024/05/J223.pdf (cards: cc-cotton)
- `acsad_pistachio_compost_2021` — Effects of Pistachio Wastes Compost on the Productivity of Pistachio Trees Var. Ashouri (Hama) — Arab Journal for Arid Environments 14(1), ACSAD; GCSAR Hama authors 2021 [syria_research] https://acsad.org/wp-content/uploads/2024/05/J276.pdf (cards: cc-pistachio)
- `acsad_pistachio_varieties_2022` — Morphological and Molecular Characterization of Some Syrian and Tunisian Pistachio Varieties (Izra, Daraa) — Arab Journal for Arid Environments 15(1-2), ACSAD 2022 [syria_research] https://acsad.org/wp-content/uploads/2024/02/J330.pdf (cards: cc-pistachio)
- `acsad_potato_daraa_2017` — تقييم بعض أصناف البطاطا المدخلة حديثاً في العروتين الربيعية والخريفية في محافظة درعا — GCSAR authors, Arab Journal for Arid Environments 10(1-2), ACSAD 2017 [syria_research] https://acsad.org/wp-content/uploads/2024/05/J54.pdf (cards: cc-potato)
- `albaath_grape_sweida_2021` — تأثير مستويات التقليم الشتوي في بعض الصفات الفيزيولوجية لصنف العنب الحلواني في ظروف محافظة السويداء — Al-Baath University Journal 43(9) 2021 [syria_research] https://journal.albaath-univ.edu.sy/index.php/Agri/article/download/69/53/187 (cards: cc-grape)
- `aljazeera_pistachio_2026` — 60 ألف هكتار وملايين الأشجار.. كيف يرسم الفستق الحلبي معالم موسمه في سوريا؟ — Al Jazeera Net, quoting the Ministry of Agriculture pistachio office 2026-08-03 [syria_news] https://www.aljazeera.net/misc/2026/8/3/60-ألف-هكتار-وملايين-الأشجار-كيف-يرسم (cards: cc-pistachio)
- `du_barley_2017` — Effect of sowing dates and seeding rates on yield components of some barley genotypes under rainfed conditions (Abu Jarash, Damascus) — Damascus University Journal of Agricultural Sciences 33(1) 2017 [syria_research] https://journal.damascusuniversity.edu.sy/index.php/agrj/article/view/109/78 (cards: cc-barley)
- `du_barley_mix_2003` — تقييم أداء خلائط متباينة المصادر من الشعير مع سلالات محلية ومحسنة ضمن ظروف الزراعة البعلية (مناطق استقرار ثانية) في سورية — Damascus University (via Shamra Academia) 2003 [syria_research] https://shamra-academia.com/show/597b12ae50f4a (cards: cc-barley)
- `du_fireblight_2021` — انتشار بكتريا Erwinia amylovora المسببة لمرض اللفحة النارية على أشجار التفاحيات في وسط وجنوب سورية — Damascus University Journal of Agricultural Sciences 34(1) (AGRIS record) 2021 [syria_research] https://agris.fao.org/search/en/records/67598efbc7a957febdfc29eb (cards: cc-apple)
- `du_grape_sweida_2018` — تقييم بعض أصناف العنب التصنيعية المدخلة إلى محافظة السويداء — Damascus University Journal of Agricultural Sciences 34(1), GCSAR authors 2018 [syria_research] https://journal.damascusuniversity.edu.sy/index.php/agrj/article/view/208/172 (cards: cc-grape)
- `du_olive_2005` — أهمية زراعة الزيتون وتطور زراعته في سورية بين عامي 1990 و2000 — Damascus University Journal 21(3+4) 2005 [syria_research] https://www.damascusuniversity.edu.sy/mag/human/FCKBIH/file/%D8%B2%D8%B1%D8%A7%D8%B9%D8%A9%20%D8%A7%D9%84%D8%B2%D9%8A%D8%AA%D9%88%D9%86.pdf (cards: cc-olive)
- `du_pistachio_hama_2026` — دراسة وصفية لأهم أصناف وطرز الفستق الحلبي في محافظة حماة — Damascus University Journal of Agricultural Sciences 41(1), GCSAR Hama 2026 [syria_research] https://journal.damascusuniversity.edu.sy/index.php/agrj/article/download/11333/4148/197405 (cards: cc-pistachio)
- `enab_2026_production` — Syria's Wheat Production Rises 292% in 2026 (Ministry of Agriculture figures via SANA) — Enab Baladi English 2026-12-07 [syria_news] https://english.enabbaladi.net/archives/2026/12/syrias-wheat-production-rises-292-in-2026/ (cards: cc-wheat, cc-barley, cc-potato, cc-tomato, cc-cotton, cc-cucumber, cc-olive, cc-citrus)
- `enab_citrus_2025` — مسارات لتحقيق ديمومة إنتاج الحمضيات في الساحل السوري — Enab Baladi, quoting the Ministry citrus office and Latakia and Tartus agriculture directorates 2025-11-30 [syria_news] https://www.enabbaladi.net/785993/ (cards: cc-citrus)
- `enab_cumin_2024` — الكمون.. محصول رابح في سوريا — Enab Baladi 2024-02-04 [syria_news] https://www.enabbaladi.net/686005/%D8%A7%D9%84%D9%83%D9%85%D9%88%D9%86-%D9%85%D8%AD%D8%B5%D9%88%D9%84-%D8%B1%D8%A7%D8%A8%D8%AD-%D9%81%D9%8A-%D8%B3%D9%88%D8%B1%D9%8A%D8%A7/?amp=1 (cards: cc-cumin)
- `fao_y4732e` — Fertilizer use by crop in the Syrian Arab Republic, Chapter 2: Agro-ecological zones and farming systems — FAO 2003 [intl_org] https://www.fao.org/4/Y4732E/y4732e06.htm (cards: cc-wheat, cc-barley, cc-lentil, cc-potato, cc-tomato, cc-cumin)
- `furat_cumin_2026` — تأثير مواعيد الزراعة وفترات الري في صفات النمو والإنتاجية لمحصول الكمون تحت ظروف محافظة دير الزور — Al-Furat University Journal, Agricultural and Veterinary Sciences 1(77) 2026 [syria_research] https://ojs.alfuratuniv.edu.sy/index.php/Agricultural-Veterinary/article/view/98/64 (cards: cc-cumin)
- `gcsar_zones` — Agro-ecological zones of Syria — GCSAR (General Commission for Scientific Agricultural Research), Syria  [syria_official] https://gcsar.gov.sy/en/?p=876 (cards: cc-wheat, cc-barley, cc-lentil, cc-grape, cc-apple)
- `icarda_lentil_nw_1992` — On-farm Assessment of Improved Crop Production Practices in Northwest Syria. II. Lentil — Experimental Agriculture 28(2), ICARDA authors 1992 [syria_research] https://dspacetest.mel.cgiar.org/items/9578a756-4994-477c-b7da-90b320763fd0/full (cards: cc-lentil)
- `icarda_lentil_sowing_1991` — Effect of Sowing Date on the Growth and Yield of Lentil in a Rainfed Mediterranean Environment — Experimental Agriculture 27(2), ICARDA (northern Syria trials) 1991 [syria_research] https://repo.mel.cgiar.org/items/fa945647-0589-4dbb-bbbc-e6597bea2c60/full (cards: cc-lentil)
- `icarda_wheat_1998` — أثر التقنيات الزراعية الحديثة على محصول القمح في سورية — Syrian Directorate of Agricultural Scientific Research with ICARDA 1998-05 [syria_research] https://mel.cgiar.org/reporting/download/hash/79whTY2T (cards: cc-wheat)
- `k4d_2017` — Agriculture in Syria (K4D Helpdesk Report 133) — K4D, University of Leeds (for UK DFID) 2017-06-26 [intl_org] https://assets.publishing.service.gov.uk/media/5bace31f40f0b62dc68af611/133_Agriculture_in_Syria.pdf (cards: cc-wheat)
- `narc_apple_2018` — الدليل الفني لإنتاج التفاح في الأردن — NCARE (Jordan) with FAO, REGEP project 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7271.pdf (cards: cc-apple)
- `narc_cucumber_2018` — الدليل الفني لإنتاج خيار البيبي في الأردن — NCARE (Jordan) with FAO, REGEP project 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7273.pdf (cards: cc-cucumber)
- `narc_grape_2018` — الدليل الفني لإنتاج العنب في الأردن — NCARE (Jordan) with FAO, REGEP project 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7275.pdf (cards: cc-grape)
- `narc_olive_2018` — الدليل الفني لإنتاج الزيتون وزيت الزيتون في الأردن — NCARE (Jordan) with FAO and Ministry of Agriculture 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7233.pdf (cards: cc-olive)
- `narc_olive_2024` — الدليل الفني لإنتاج الزيتون وزيت الزيتون في الأردن، الطبعة الثانية — NARC (Jordan), REGEP project 2024 [neighbour_country] https://www.narc.gov.jo/ebv4.0/root_storage/ar/eb_list_page/olive.pdf (cards: cc-olive)
- `narc_pomegranate_2018` — الدليل الفني لإنتاج الرمان في الأردن — NCARE (Jordan) with FAO, REGEP project 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7236.pdf (cards: cc-pomegranate)
- `narc_tomato_2018` — الدليل الفني لإنتاج البندورة في الأردن — NCARE (Jordan) with FAO and Ministry of Agriculture 2018 [neighbour_country] https://portal.jordan.gov.jo/OD/files/7279.pdf (cards: cc-tomato)
- `qou_citrus_2011` — الحمضيات — Al-Quds Open University (Palestine) 2011 [neighbour_country] https://qou.edu/ar/sciResearch/pdf/book/citrus_fruits.pdf (cards: cc-citrus)
- `sana_apple_sweida_2025` — زراعة السويداء تدعو إلى مكافحة دودة ثمار التفاح في المناطق على ارتفاع أكثر من 1400 متر — SANA, quoting the Suwayda Agriculture Directorate 2025-05-11 [syria_official] https://sana.sy/governorates/alsoaydaa/2217062/ (cards: cc-apple)
- `sana_cotton_hasaka_2026` — يوم حقلي في الحسكة يعرّف بمزايا القطن «حلب 90» — SANA 2026-10-23 [syria_official] https://sana.sy/locals/2614838/ (cards: cc-cotton)
- `sana_wheat_2025` — وزارة الزراعة تصدر توصيات فنية لزراعة القمح — SANA, quoting the Ministry of Agriculture Directorate of Extension 2025-12-04 [syria_official] https://sana.sy/locals/2343963/ (cards: cc-wheat)
- `syriatv_pistachio_rot_2024` — مرض يهاجم أشجار الفستق الحلبي في حماة وينذر بتدني الإنتاج — Syria TV, quoting farmers, extension staff and the Ministry pistachio office 2024-06-23 [syria_news] https://www.syria.tv/%D9%85%D8%B1%D8%B6-%D9%8A%D9%87%D8%A7%D8%AC%D9%85-%D8%A3%D8%B4%D8%AC%D8%A7%D8%B1-%D8%A7%D9%84%D9%81%D8%B3%D8%AA%D9%82-%D8%A7%D9%84%D8%AD%D9%84%D8%A8%D9%8A-%D9%81%D9%8A-%D8%AD%D9%85%D8%A7%D8%A9-%D9%88%D9%8A%D9%86%D8%B0%D8%B1-%D8%A8%D8%AA%D8%AF%D9%86%D9%8A-%D8%A7%D9%84%D8%A5%D9%86%D8%AA%D8%A7%D8%AC (cards: cc-pistachio)
- `tikrit_chickpea_notes` — محاضرات محاصيل بقول: الحمص — Tikrit University, College of Agriculture (Iraq), lecture notes  [neighbour_country] https://www.cagr.tu.edu.iq/images/mohadharat%20derasat%20ulya%202025/dawd%20mdb/m6-bqwl.pdf (cards: cc-chickpea)
- `tikrit_lentil_notes` — محاضرات محاصيل بقول: العدس — Tikrit University, College of Agriculture (Iraq), lecture notes  [neighbour_country] https://cagr.tu.edu.iq/images/mohadharat%20derasat%20ulya%202025/dawd%20mdb/m8-bqwl.docx.pdf (cards: cc-lentil)
- `tishreen_chickpea_hama_2017` — تأثير مواعيد الزراعة والكثافات النباتية على إنتاجية الحمص الشتوي (غاب 4) في محافظة حماه — Tishreen University Journal, Biological Sciences; Al-Ghab GCSAR centre 2017 [syria_research] https://journal.latakia-univ.edu.sy/index.php/bioscnc/ar/article/download/4042/3822/15458 (cards: cc-chickpea)
- `tishreen_citrus_latakia_2022` — الخصائص البيئية والجغرافية المؤثرة في إنتاجية مزارع الحمضيات في محافظة اللاذقية — Tishreen University Journal, Biological Sciences 44(5) 2022 [syria_research] https://journal.latakia-univ.edu.sy/index.php/bioscnc/ar/article/download/12183/12057/61997 (cards: cc-citrus)
- `tishreen_lentil_2019` — موقع ودور محصول العدس في زراعة البقوليات الغذائية الجافة السورية — Tishreen University Journal, Biological Sciences 31(5) (AGRIS record) 2019 [syria_research] https://agris.fao.org/search/ar/records/6759c30f0ce2cede71cb42a7 (cards: cc-lentil)
- `wikifarmer_pistachio_planting` — زرع شجرة الفستق - عدد أشجار الفستق لكل هكتار — Wikifarmer  [general_guide] https://wikifarmer.com/library/ar/article/زرع-شجرة-الفستق-عدد-أشجار-الفستق-لكل-ه (cards: cc-pistachio)
- `wikifarmer_wheat_harvest` — محصول القمح: حصاد القمح وتخزينه — Wikifarmer  [general_guide] https://wikifarmer.com/library/ar/article/%D9%85%D8%AD%D8%B5%D9%88%D9%84-%D8%A7%D9%84%D9%82%D9%85%D8%AD-%D8%AD%D8%B5%D8%A7%D8%AF-%D8%A7%D9%84%D9%82%D9%85%D8%AD-%D8%AA%D8%AE%D8%B2%D9%8A%D9%86-%D8%A7%D9%84%D9%82%D9%85%D8%AD (cards: cc-wheat)
