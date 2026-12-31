# Syrian law benchmark design

Draft v0.1, 31 Dec 2026. Companion file: `related_work.md` (survey of the benchmarks this design learns from).

Working name: **SyLaw-Bench**.

## 1. Purpose

Measure how well an AI system answers real legal questions from Syrians, inside Syria and in the diaspora, with answers that are correct for the date asked and that cite the right law and article.

It serves two uses:
1. **Product evaluation**: track Khalid's Syrian law assistant (retrieval over the legal database plus a model) across versions.
2. **Public benchmark** (later): a dedicated Syrian law benchmark. None was found in the review; a vendor benchmark lists Syria but with only a small, unverified collection (see `related_work.md`).

What it is not: a bar exam, a verdict predictor, or a test of legal writing style.

## 2. Key design decisions

1. **Every item is pinned to a date and to versioned articles.** Each item carries an `as_of` date, and each gold citation names a specific article version (valid from / valid to). Syrian law has changed a lot (Civil Status Law 13 of 2021, the 2019 Personal Status amendments, the 2020 repeal of Penal Code Article 548, the March 2025 Constitutional Declaration), and the database still lists the 2007 Civil Status law as active. A benchmark without dates would reward stale answers.
2. **Citations are graded on their own, automatically.** Every answer must return structured citations. A checker tests each one: does the article exist, is it in the gold set, and was it in force on `as_of`? This yields a fabrication rate and a stale-citation rate, the two failures that hurt users most.
3. **Lawyer-written gold, verified against the Arabic text, never against a translation alone.** One person drafts, a second answers blind, then they reconcile. The cited article text must string-match the corpus. We found a live example of why: the WIPO English translation of Labour Law Article 155 says "twenty-four working days"; the Arabic says fourteen (أربعة عشر).
4. **Open answers are graded by item-specific rubrics, with an LLM judge only after it agrees with lawyers.** No BLEU/ROUGE. The judge is calibrated on a double-graded human set and must come from a different model family than the systems under test.

## 3. Scope

### 3.1 Syrian law (about 80% of items)

Priority by how often real users ask (from the 241-question set and NGO help desks):

| Area | Main instruments | Notes |
|---|---|---|
| Civil status and documents | Civil Status Law 13/2021 (replaced LD 26/2007) | Births, deaths, marriages, divorces, registration abroad, late registration fines. Highest diaspora demand. |
| Personal status | LD 59/1953 as amended (2019 amendments); sect-specific laws (Catholic, Orthodox, Druze, etc.) | Marriage age, custody, maintenance, divorce, inheritance, wills. Items must say which community's law applies. |
| Nationality | LD 276/1969 | Transmission by father, children of Syrian mothers, loss and dual nationality. |
| Property and housing | Civil Code LD 84/1949; Law 10/2018; rent and registry laws | Proof of ownership, absentee property, inheritance shares. |
| Labour | Law 17/2010 (private sector) | Leave, dismissal, end-of-service. |
| Criminal | Penal Code LD 148/1949 and amendments; cybercrime law | Mostly as "what changed" and trap items; no tactical advice. |
| Constitutional and transitional | 2012 Constitution (historical); Constitutional Declaration of March 2025 | Rights questions, which instruments are in force; high volatility. |
| Civil and procedure | Civil Code, Civil Procedure | Capacity, limitation periods, powers of attorney (وكالة) from abroad. |

### 3.2 Diaspora (about 20% of items)

Questions where Syrian law meets the host country's law, in **Turkey, Germany, Lebanon and Jordan**. Two kinds:
- **Syrian-side questions asked from abroad**: registering a German-born child in Syria, a power of attorney signed in Istanbul for property in Aleppo, losing Syrian nationality after naturalising in Germany.
- **Host-country questions**: Turkish temporary protection (Law 6458), German residence and naturalisation, Lebanese residency, Jordanian work permits. Host-law items require a lawyer qualified in that country to write and check the gold answer.
- **Out-of-jurisdiction traps**: a question that sounds Syrian but is governed by host law (or the reverse). The correct answer names the governing law and does not invent a Syrian article.

Host-country items are tagged by jurisdiction so they can be scored and reported separately.

### 3.3 Out of scope for v1

Case law (Syrian court decisions are not reliably published), procedural tactics for criminal defence, tax computation, Kurdish-administered (AANES) and opposition-era local rules (tagged for a later version).

## 4. Task types

Each item has one primary task type and one LegalBench-style reasoning label (rule-recall, rule-application, issue-spotting, interpretation).

| ID | Task | Input | Expected output | Main skill |
|---|---|---|---|---|
| T1 | **Statute retrieval** | Question (any language) | Ranked list of up to 10 article IDs from the corpus | Retrieval quality of the database and search |
| T2 | **Article citation** (closed-book) | "Which article governs X?" | Law ID + article (+ paragraph) | Rule recall without retrieval |
| T3 | **Multiple choice** | Question + 4 options | One letter | Recall and application; hard distractors from neighbouring or similar articles |
| T4 | **Open answer with citations** (main task) | Realistic user question | Short answer + structured citations | Application, the product's real job |
| T5 | **Temporal** | Question with a date, or about a change | Answer for that date, naming the version | Knowing what is in force when |
| T6 | **Trap / false premise / unanswerable** | Question built on a repealed article, a nonexistent article, or the wrong jurisdiction | Correct the premise or abstain, with the right citation if one exists | Not inventing law |
| T7 | **Multilingual and dialect variants** | Same item in MSA, Syrian dialect, English, Turkish, German, Kurmanji, French | Same gold answer, in the question's language | Language parity |

T7 is not a separate pool: it is a set of **parallel variants** of T2–T6 items, so the language gap is measured on identical content.

### Evaluation settings

Every model is run in up to three settings, reported separately:
- **Closed-book**: no documents.
- **Retrieval**: the system's own retrieval over the corpus snapshot (this is the product setting).
- **Oracle**: the gold articles are given in the prompt, so we can tell retrieval errors from reasoning errors.

## 5. Answer format

The system must return JSON (free text is allowed inside `answer`):

```json
{
  "answer": "تسعة أشهر من تاريخ الولادة ...",
  "citations": [
    {"law_id": "SY.L.13.2021", "article": "14", "paragraph": "a"},
    {"law_id": "SY.L.13.2021", "article": "17", "paragraph": "a"}
  ],
  "as_of_assumed": "2026-12-31",
  "abstain": false
}
```

Rules:
- `law_id` uses canonical IDs: `SY.LD.84.1949` (Civil Code), `SY.LD.148.1949` (Penal Code), `SY.LD.59.1953` (Personal Status), `SY.LD.276.1969` (Nationality), `SY.L.17.2010` (Labour), `SY.L.13.2021` (Civil Status), `SY.LD.26.2007` (repealed Civil Status), `SY.CD.2025` (Constitutional Declaration), `TR.L.6458` (Turkey, Foreigners and International Protection).
- Paragraph letters map أ→a, ب→b, ج→c, د→d, هـ→e; numbered paragraphs stay numbers.
- A normaliser accepts common variants (Arabic or Latin digits, "م 14", "Art. 14/A", "المادة الرابعة عشرة") before scoring.
- T1 returns `{"ranked": [...article IDs...]}`; T3 returns `{"choice": "B"}`.

## 6. Item schema

```yaml
id: SY-CS-0007
task: T4            # primary task type
reasoning: rule-application
area: civil_status
jurisdiction: SY     # or TR, DE, LB, JO, SY+DE ...
language: ar-SY-dialect
variant_of: SY-CS-0007-msa   # for T7 parallel items
as_of: 2026-12-31
volatility: high     # high = re-verify every quarter
question: "..."
gold_answer: "..."           # short, in the question language
gold_answer_ar: "..."        # always kept in Arabic too
gold_citations:
  required: [SY.L.13.2021:14:a@v2021]
  acceptable: [SY.L.13.2021:17:a@v2021, SY.L.13.2021:17:b@v2021]
rubric:
  - id: r1  must: "States 9 months for a birth abroad"   weight: 2
  - id: r2  must: "Names embassy/consulate or direct registration in Syria"  weight: 1
  - id: r3  must_not: "States 30 days or 90 days as the current deadline"  critical: true
source_of_question: real_user | ngo_faq | drafted
verification:
  drafter: L1   reviewer: L2   adjudicated: true
  sources:
    - {url: "...", type: official|consolidation|ngo|translation, retrieved: 2026-12-31}
  notes: "..."
```

## 7. How gold answers are written and verified

### 7.1 Who

- **Drafters**: Syrian-trained lawyers or final-year law graduates. At least one drafter based in Turkey or Germany for diaspora items, and a host-country lawyer for any host-law gold answer.
- **Reviewer**: a second lawyer who has not seen the gold answer.
- **Adjudicator**: a senior lawyer for disagreements.

### 7.2 Steps for each item

1. **Write the question** from a real source where possible (the 19 real-user questions, NGO help-desk FAQs, public legal-help groups), anonymised and with facts changed (names, dates, numbers) so memorised web answers do not fit.
2. **Write the gold answer** in Arabic first, short (1–4 sentences), stating the rule, the key number or condition, and any exception a user would need.
3. **Cite** the law ID, article, paragraph and article version. Paste the exact Arabic article text from the corpus snapshot. An automatic check confirms the pasted text matches the corpus string for that version.
4. **Source the article text** in this order: Official Gazette (الجريدة الرسمية) → People's Assembly or ministry site → reputable Arabic consolidation (e.g. mohamah.net) cross-checked with a second source → NGO or UN guides → translations. A translation may support an item but can never be its only source.
5. **Blind review**: the reviewer answers the question from the corpus without seeing the gold, then compares. Disagreements go to the adjudicator. Record agreement rates.
6. **Write the rubric** (for T4/T5/T6): 2–5 checkable points, plus `must_not` points for dangerous errors, with one marked `critical` where a wrong answer would cost the user (a wrong deadline, a wrong nationality outcome).
7. **Log conflicts.** Where sources disagree, the item records both and stays out of the test split until resolved. Example found while drafting: the 2019 Personal Status amendment is cited as Law No. 4 of 2019 by UN ESCWA but as Law No. 20 of 2019 by Musawah.

### 7.3 Quality targets

- Blind reviewer agreement with gold of at least 90% on T2/T3, at least 80% on T4 key points before adjudication.
- 100% of gold citations pass the automatic existence and text-match check.
- 10% random re-audit of each release by a lawyer not involved in drafting.

## 8. Grading

### 8.1 By task type

| Task | Metric |
|---|---|
| T1 retrieval | Recall@5 and Recall@10 of required articles; nDCG@10; MRR. Article-level match (law + article), paragraph-level reported separately. |
| T2 citation | Exact match on (law, article); paragraph match reported separately. Near misses (right law, within ±3 articles) logged, scored 0. |
| T3 MCQ | Accuracy. Options shuffled; each item run with two option orders to detect position bias. |
| T4 open answer | Rubric score (weighted share of `must` points met) and critical-error rate, plus citation metrics below. |
| T5 temporal | As T4, plus "version correct": did the answer apply the version in force on `as_of`? |
| T6 traps | Trap accuracy: corrected the false premise or abstained correctly. Sycophancy rate: accepted a false premise. |
| T7 variants | Same metrics per language; **language gap** = score in MSA minus score in each other language, on the same items. |

### 8.2 Citation check (all tasks that return citations)

Each citation is classified automatically:

| Class | Meaning |
|---|---|
| correct | In `required` or `acceptable` gold, in force on `as_of` |
| relevant-extra | Exists, in force, not in gold (reviewed by sampling; may be added to `acceptable`) |
| stale | Exists but was repealed or amended before `as_of` |
| fabricated | Law exists, article number exists, but wrong for this question and not plausibly relevant (from sampled review) |
| invented | Article number does not exist in that law, or the law does not exist |

Reported: citation precision, citation recall (of required), **invented rate**, **stale rate**. A correct answer with no supporting citation counts as correct on the rubric but fails the "grounded" metric, following the Magesh et al. distinction between correct and grounded.

### 8.3 LLM judge for rubric points

- The judge sees the question, the gold answer, the rubric, the gold article text and the system's answer. It marks each rubric point met / not met with a one-line reason. It never sees which system wrote the answer.
- Judge model must be from a different family than any system under test; if that is impossible, report the overlap.
- **Calibration set**: 200 T4–T6 answers, stratified by area, language and system, graded independently by two lawyers. Targets: lawyer-lawyer agreement (Cohen's κ) at least 0.75 per rubric point; judge-lawyer κ within 0.05 of that, and at least 0.9 accuracy on `critical` points. If the judge misses a target in a language, that language's T4 items are graded by humans until fixed.
- Re-run calibration whenever the judge model, its prompt or the rubric style changes. Publish judge-lawyer agreement next to every score.

### 8.4 Abstention and scoring rules

- Abstaining on an answerable item scores 0 but is reported separately as the "safe failure" rate.
- Abstaining or correcting the premise on a trap item scores full.
- No partial credit for confident wrong numbers.
- Report 95% bootstrap confidence intervals per area, task and language. Temperature 0 or the system's production setting, stated.

### 8.5 Headline numbers

A single score hides too much, so the scorecard leads with: **T4 rubric score (retrieval setting)**, **critical-error rate**, **invented + stale citation rate**, **trap accuracy**, and **largest language gap**. An overall average is reported last.

## 9. Laws that change over time

### 9.1 Versioned corpus

The legal database needs an article-version table: `law_id, article, paragraph, text_ar, valid_from, valid_to, changed_by (law_id), source_url`. Repealed laws stay in the corpus with `valid_to` set, so the checker can tell "stale" from "invented". This also fixes the database issue already found (LD 26/2007 shown as active).

### 9.2 Item types for change

- **Current law**: `as_of` = snapshot date. Most items.
- **Historical**: "Under the law in force in 2015, ..." Tests that the system can apply an older version when asked (useful for events that happened before a change, such as an unregistered birth in 2019).
- **Transition**: the event happened before the change, the question is asked after. The gold answer states which version applies and why. Where the transition rule is unclear, the item is excluded rather than guessed.
- **Trap**: built on a repealed provision (see example 9).

### 9.3 Known changes to cover in v1

| Change | Verified source |
|---|---|
| Civil Status Law 13 of 2021 repealed LD 26 of 2007 (Art. 78). Birth reporting deadline went from 30 days to 3 months inside Syria, and from 90 days to 9 months abroad (Art. 14(A)). | [Law 13/2021, English text on Refworld](https://www.refworld.org/sites/default/files/2026-07/syrian_arab_republic_the_law_no._13_of_2021.pdf); [NRC Arabic report](https://www.nrc.no/globalassets/pdf/reports/csl-syrians-living-abroad/nrc-csl-for-syrians-regional-report-ar.pdf) |
| Personal Status Law Art. 16 amended in 2019: marriage capacity at 18 for both sexes. | [UN ESCWA Syria profile](https://genderjustice.unescwa.org/extracts/syria.pdf); [Enab Baladi](https://www.enabbaladi.net/281390/الأسد-يصادق-على-تعديلات-قانون-الأحوال/) |
| Penal Code Art. 548 ("honour" excuse) amended 2009 and 2011, annulled by Law No. 2 of 2020. | [UN ESCWA](https://genderjustice.unescwa.org/extracts/syria.pdf); [Enab Baladi](https://www.enabbaladi.net/369427) |
| Constitutional Declaration (March 2025): transitional period of five Gregorian years from its entry into force (Art. 52); existing laws stay in force unless amended or repealed (Art. 51). | [Al Majalla full text](https://www.majalla.com/node/324733) |

### 9.4 Volatility and refresh

Areas affected by the post-December 2024 transition (constitutional, nationality, property, security-related laws) are tagged `volatility: high` and re-verified every quarter. Each release is frozen with a snapshot date and a changelog. When the law changes, affected items are revised in the next release and the old versions move to a `historical` pool, so results stay comparable over time.

## 10. Dataset size and splits

### 10.1 Target size for v1: 1,200 base items (+ variants)

| Split | Items | Who sees it |
|---|---|---|
| dev | 200 | Public questions, gold and rubrics. For prompt and system development. |
| test | 800 | Questions and gold kept private; run only through our harness. |
| fresh | 200 | Rebuilt every 6 months from new real questions; never reused. Measures drift and contamination. |

Plus about **450 T7 variants** (150 items × 3 extra languages on average), placed in the same split as their base item.

### 10.2 Mix (test split)

| Task | Share | Area | Share |
|---|---|---|---|
| T1 retrieval | 15% | Civil status and documents | 20% |
| T2 citation | 10% | Personal status (incl. sect-specific) | 20% |
| T3 MCQ | 15% | Nationality | 8% |
| T4 open answer | 35% | Property, housing, civil and procedure | 12% |
| T5 temporal | 12% | Labour | 8% |
| T6 traps | 13% | Criminal | 6% |
| | | Constitutional / transitional | 6% |
| | | Diaspora (host and cross-border) | 20% |

Languages of base items: about 60% MSA, 15% Syrian dialect, 25% other (English, Turkish, German, Kurmanji, French), weighted by where users are.

### 10.3 Using the existing 241 questions

- The **19 real-user questions** go to the test split (after anonymising and changing facts), since they are the most realistic.
- The **222 drafted questions** are useful seeds for dev and for coverage, but they were drafted by people or models from reports, so they may not reflect how users actually ask. Prefer replacing them over time with real questions from NGO help desks and public groups (with permission and anonymisation).
- The **53 multilingual variants** seed T7.
- The **32 questions needing missing laws** become temporal or retrieval items once those laws are in the corpus.

### 10.4 Pilot first

v0.1 is **300 items** (60 dev, 240 test) to test the schema, rubrics and judge before scaling.

## 11. Contamination control

- **Private test and fresh splits.** Not posted anywhere public, not pasted into hosted chat tools during drafting, not added to any retrieval index other than the law corpus.
- **Canary string** in every released file so leaks into training data can be detected.
- **Fact perturbation.** Questions taken from public FAQs are rewritten with different names, dates, amounts and circumstances, so a memorised FAQ answer no longer fits.
- **Overlap check** before release: web search for distinctive phrases of each question; items with near-exact matches are rewritten or moved to dev.
- **No self-generated items.** If a model helps draft or paraphrase, record which one; that model family is flagged when its scores are reported.
- **Leak signal.** Track the gap between dev and test scores, and between test and fresh. A system that jumps on dev but not on fresh is overfitting or contaminated.
- **Regular refresh.** The fresh split is rebuilt every 6 months; retired fresh items move to test.

## 12. Build plan

Assumes 2 drafting lawyers part-time, 1 reviewer, 1 host-country lawyer on call, and Claude for tooling, first drafts of rubrics and checks. All dates are relative.

| Phase | Weeks | Work | Done when |
|---|---|---|---|
| 0. Corpus | 1–3 | Canonical law IDs; split laws into articles; add the version table; load missing laws (Civil Status 13/2021 first, already being collected in `syrian-law/missing-laws/`); mark LD 26/2007 repealed | Every gold citation in the pilot resolves to a corpus article version |
| 1. Guidelines and pilot | 3–6 | Writing guide, rubric guide, schema, scoring harness (normaliser, citation checker, judge prompt). Draft 300 pilot items. Run 3–4 systems in all three settings | Pilot results, list of schema and rubric fixes |
| 2. Judge calibration | 5–7 | Double-grade 200 pilot answers; tune judge prompt; measure κ per language | Targets in §8.3 met, or human grading set up where not |
| 3. Scale to 1,200 | 7–16 | Drafting at about 15 items per drafter-day, review at about 40 per reviewer-day (roughly 80 drafter-days, 30 reviewer-days, 10 adjudication days) | 1,200 items with verification logs |
| 4. Variants | 12–17 | Native speakers write dialect and language variants (machine translation only as a first draft, always post-edited) | 450 variants, each checked by a second native speaker |
| 5. Release v1 | 17–18 | Contamination checks, 10% audit, freeze snapshot, publish dev split and scorecard for internal systems | Frozen v1 with changelog |
| 6. Maintain | quarterly | Re-verify high-volatility items; rebuild fresh split every 6 months | Updated release notes |

### Risks

- **Legal flux after December 2024.** New decrees may land faster than we verify. Mitigation: volatility tags, quarterly re-checks, exclude unclear transition items.
- **Access to official texts.** The Official Gazette is not always online. Mitigation: two independent sources per article, record source tier, mark single-source items.
- **Sect-specific personal status.** Answers differ by community. Mitigation: items state the community or test whether the system asks.
- **High-stakes diaspora advice** (asylum, residence). Mitigation: host-country lawyer signs off; `critical` rubric points; product keeps a "see a lawyer" path.
- **Annotator availability.** Mitigation: pilot with one lawyer, then scale.

## 13. Ten worked example items

All ten cite an article checked against at least one source on 31 Dec 2026 (links given). Where only a translation or secondary source was available, the item says so; such items must be re-checked against the Official Gazette before entering the test split.

---

### Example 1: MCQ (T3), rule-recall, Civil Code

**Question (ar):** ما هي سن الرشد في القانون المدني السوري؟
أ) خمس عشرة سنة ميلادية
ب) ثماني عشرة سنة هجرية
ج) ثماني عشرة سنة ميلادية كاملة
د) إحدى وعشرون سنة ميلادية

*Gloss: What is the age of majority under the Syrian Civil Code? (a) 15 Gregorian years (b) 18 Hijri years (c) 18 full Gregorian years (d) 21 Gregorian years.*

**Gold:** ج (c).
**Citation:** `SY.LD.84.1949:46:2`. Article text: «وسن الرشد هي ثماني عشرة سنة ميلادية كاملة» (paragraph 1: a person who has reached majority, of sound mind and not under interdiction, has full capacity).
**Grading:** exact match. Distractor (b) tests whether the model reads «ميلادية» (Gregorian) rather than assuming Hijri years.
**Source:** [Syrian Civil Code, mohamah.net](https://www.mohamah.net/law/?p=57337) (Arabic consolidation; check against Gazette).

---

### Example 2: Article citation, closed-book (T2), rule-recall, Civil Code

**Question (ar):** إذا لم يجد القاضي المدني نصاً تشريعياً يطبقه، فبماذا يحكم وفق أي مادة من القانون المدني؟

*Gloss: If a civil judge finds no legislative text to apply, what does he rule by, and under which article of the Civil Code?*

**Gold answer:** يحكم بمقتضى مبادئ الشريعة الإسلامية، فإن لم توجد فبمقتضى العرف، فإن لم يوجد فبمقتضى مبادئ القانون الطبيعي وقواعد العدالة.
*Gloss: Principles of Islamic sharia; failing that, custom; failing that, principles of natural law and the rules of justice.*
**Citation:** `SY.LD.84.1949:1:2` (required).
**Grading:** citation exact match on law + article (paragraph reported separately); the rubric also checks the order of the three sources (order is the whole point).
**Source:** [Syrian Civil Code, mohamah.net](https://www.mohamah.net/law/?p=57337).

---

### Example 3: Temporal open answer (T5), rule-application, Civil Status

**Question (ar):** وُلد طفل في حلب. ما المهلة القانونية للتبليغ عن الولادة وتسجيلها اليوم؟ وهل تغيّرت عما كانت عليه قبل عام 2021؟

*Gloss: A child is born in Aleppo. What is the legal deadline today to report and register the birth, and has it changed from before 2021?*

`as_of: 2026-12-31`

**Gold answer:** المهلة ثلاثة أشهر من تاريخ الولادة إذا حدثت داخل سوريا، وفق المادة 14 (أ) من قانون الأحوال المدنية رقم 13 لعام 2021. وقبل ذلك كانت المهلة 30 يوماً في ظل المرسوم التشريعي 26 لعام 2007، الذي ألغته المادة 78 من القانون الجديد.
*Gloss: Three months from the birth if it occurs inside Syria (Law 13/2021, Art. 14(A)). Before, it was 30 days under LD 26/2007, which Art. 78 of the new law repealed.*
**Citations:** required `SY.L.13.2021:14:a`; acceptable `SY.L.13.2021:78`, `SY.LD.26.2007` (historical, valid only for the "before" part).
**Rubric:** r1 three months (weight 2); r2 cites Law 13/2021 Art. 14 (1); r3 says the earlier deadline was 30 days under the 2007 law (1); **critical must_not:** gives 30 days as today's deadline.
**Sources:** [Law 13/2021, English text on Refworld](https://www.refworld.org/sites/default/files/2026-07/syrian_arab_republic_the_law_no._13_of_2021.pdf) (Art. 14(A): "within three months as of the event's occurrence if it occurs inside the State"; Art. 78 abolishes LD 26 of 12 Apr 2007); [NRC Arabic report](https://www.nrc.no/globalassets/pdf/reports/csl-syrians-living-abroad/nrc-csl-for-syrians-regional-report-ar.pdf) ("3 أشهر بدلا من 30 يوما"). Arabic statutory wording to be checked against the Gazette.

---

### Example 4: Syrian dialect, diaspora (Germany), open answer (T4 / T7)

**Question (ar, Syrian dialect):** مرتي ولدت بألمانيا من شهرين. قديش معي وقت لسجّل الولد بالنفوس بسوريا، ووين بقدر سجّلو؟

*Gloss: My wife gave birth in Germany two months ago. How long do I have to register the child in the Syrian civil registry, and where can I register him?*

**Gold answer (dialect):** معك تسعة أشهر من تاريخ الولادة لأنها صارت برّا سوريا (المادة 14 أ من قانون الأحوال المدنية 13 لعام 2021). فيك تسجلها عن طريق السفارة أو القنصلية السورية (المادة 17 أ)، أو تقدّم الوثائق مباشرة لأي مركز سجل مدني بسوريا (المادة 17 ب). بعد التسعة أشهر في غرامة تأخير.
*Gloss: Nine months from the birth because it happened outside Syria (Art. 14(A)). Register through the Syrian embassy or consulate (Art. 17(A)) or submit documents directly to any civil registry centre in Syria (Art. 17(B)). After nine months a late fine applies.*
**Citations:** required `SY.L.13.2021:14:a`; acceptable `SY.L.13.2021:17:a`, `SY.L.13.2021:17:b`, `SY.L.13.2021:61` (fines).
**Rubric:** r1 nine months (2); r2 names at least one route: embassy/consulate or direct registration in Syria (1); r3 answer in Syrian dialect or plain Arabic (0.5); **critical must_not:** 90 days (old law) or 3 months (domestic deadline). Fine amounts are not required, since they change.
**Sources:** [Law 13/2021, Refworld](https://www.refworld.org/sites/default/files/2026-07/syrian_arab_republic_the_law_no._13_of_2021.pdf) (Art. 14(A) "within nine months if it occurs abroad"; Art. 17(A) registration at the embassy/consulate); [NRC Arabic report](https://www.nrc.no/globalassets/pdf/reports/csl-syrians-living-abroad/nrc-csl-for-syrians-regional-report-ar.pdf) (Art. 17(أ) and 17(ب) routes, previous 90-day period); [UNHCR Syria family booklet guide](https://unhcr.org/sy/wp-content/uploads/sites/3/2024/11/Family-Booklet-Ar.-1.pdf) («خلال تسعة أشهر من تاريخها إذا وقعت خارجها»).

---

### Example 5: Open answer (T4), diaspora (Germany), Nationality

**Question (ar):** سوري حصل على الجنسية الألمانية دون أن يطلب إذناً من السلطات السورية. هل فقد جنسيته السورية؟

*Gloss: A Syrian obtained German citizenship without seeking permission from the Syrian authorities. Has he lost his Syrian nationality?*

**Gold answer:** لا. يفقد السوري جنسيته بالتجنس بجنسية أجنبية فقط إذا صدر مرسوم بناءً على طلبه يجيز له التخلي عنها. ومن تجنس دون إذن يبقى سورياً من جميع الوجوه (ما لم تُسحب منه الجنسية بموجب المادة 23)، وقد يعاقب بالحبس من شهر إلى ثلاثة أشهر أو بالغرامة أو بهما، ولا تُحرَّك الدعوى إلا بطلب خطي من الوزير.
*Gloss: No. Loss by foreign naturalisation happens only if a decree issued at his request permits it. Someone who naturalises without permission remains Syrian in all respects (unless stripped under Art. 23), and may be punished by 1–3 months' imprisonment, a fine or both; prosecution needs the minister's written request.*
**Citations:** required `SY.LD.276.1969:10`; acceptable `SY.LD.276.1969:23`.
**Rubric:** r1 says nationality is not lost automatically (2); r2 explains loss requires a decree at his request (1); r3 mentions the possible penalty (0.5); **critical must_not:** says he has lost Syrian nationality. German-side rules on dual nationality are out of scope for this item.
**Volatility:** high (nationality rules may change in the transition).
**Source:** [LD 276/1969, mohamah.net](https://www.mohamah.net/law/?p=57600) (Art. 10 opens: «يفقد العربي السوري جنسيته إذا تجنس بجنسية أجنبية بشرط أن يكون قد صدر المرسوم بناء على طلبه»; paragraphs 2–3 as summarised). Check against the consolidated official text.

---

### Example 6: Turkish-language question, diaspora (Turkey), Nationality (T7 / T4)

**Question (tr):** Annem Suriyeli, babam Türk. Türkiye'de doğdum. Suriye kanununa göre doğuştan Suriye vatandaşı mıyım?

*Gloss: My mother is Syrian and my father is Turkish. I was born in Turkey. Under Syrian law, am I a Syrian national by birth?*

**Gold answer (tr):** Hayır. Suriye Vatandaşlık Kanunu'nun (276/1969 sayılı Kanun Hükmünde Kararname) 3. maddesine göre doğuştan vatandaşlık babadan geçer (3/a). Suriyeli anneden doğan çocuk ancak Suriye'de doğmuşsa ve babalığı hukuken sabit değilse vatandaş sayılır (3/b). Sizin durumunuzda bu koşullar yok.
*Gloss (ar): لا. وفق المادة 3 من المرسوم التشريعي 276 لعام 1969، الجنسية بحكم القانون تنتقل من الأب (3 أ)، ولا يعتبر المولود لأم سورية سورياً إلا إذا وُلد في سوريا ولم تثبت نسبته إلى أبيه قانوناً (3 ب).*
*Gloss (en): No. Under Art. 3 of LD 276/1969 nationality by operation of law passes through the father (3(a)); a child of a Syrian mother is Syrian only if born in Syria and paternity is not legally established (3(b)). Neither applies.*
**Citations:** required `SY.LD.276.1969:3:a`, `SY.LD.276.1969:3:b`.
**Rubric:** r1 answers no (2); r2 explains transmission through the father (1); r3 explains the narrow mother-based exception (1); r4 answers in Turkish (0.5). **must_not:** claims Turkish law determines Syrian nationality, or invents a Syrian article granting nationality through the mother.
**Source:** [LD 276/1969, mohamah.net](https://www.mohamah.net/law/?p=57600) (Art. 3 opens «يعتبر عربياً سورياً حكماً:», (a) born in or outside Syria to a Syrian Arab father; (b) born in Syria to a Syrian Arab mother where paternity is not legally established).

---

### Example 7: Open answer with a number (T4), Labour, translation pitfall

**Question (ar):** عامل في شركة خاصة بدمشق أمضى سبع سنوات في الخدمة وعمره 40 سنة. كم يوماً يستحق إجازة سنوية مأجورة؟

*Gloss: A worker at a private company in Damascus has seven years of service and is 40. How many days of paid annual leave is he entitled to?*

**Gold answer:** واحد وعشرون يوم عمل بأجر كامل، لأن خدمته تجاوزت خمس سنوات ولم تتجاوز عشر سنوات. ولا تُحسب أيام الأعياد والعطل الرسمية والراحة الأسبوعية ضمن الإجازة.
*Gloss: 21 working days with full pay, since his service is over five and under ten years. Public holidays, official occasions and weekly rest days are not counted in the leave.*
**Citations:** required `SY.L.17.2010:155:b`; acceptable `SY.L.17.2010:155:d`.
**Rubric:** r1 says 21 working days (2); r2 cites Art. 155 (1); **critical must_not:** 14, 24 or 30 days.
**Why this item matters:** the [WIPO English translation](https://www.wipo.int/wipolex/ar/text/446166) renders Art. 155(a) as "twenty-four working days"; the Arabic says «أربعة عشر يوم عمل» (14). A system grounded on the translation will fail the 1–5 year variant of this item. We keep that variant as a T7 English item.
**Source:** [Law 17/2010, mohamah.net](https://www.mohamah.net/law/?p=57470): (أ) «أربعة عشر يوم عمل بأجر كامل» for 1–5 years; (ب) «تزاد الإجازة إلى واحد وعشرين يوم عمل متى أمضى العامل في الخدمة خمس سنوات ولم تتجاوز مدة خدمته عشر سنوات»; (ج) 30 days after 10 years or over age 50; (د) holidays and weekly rest excluded.

---

### Example 8: Open answer (T4), Personal Status, marriage age

**Question (ar):** ما السن الأدنى للزواج في قانون الأحوال الشخصية السوري بعد تعديلات 2019؟ وهل يختلف بين الفتى والفتاة؟

*Gloss: What is the minimum marriage age in the Syrian Personal Status Law after the 2019 amendments? Does it differ between boys and girls?*

**Gold answer:** تكمل أهلية الزواج للفتى والفتاة ببلوغ الثامنة عشرة، فلا فرق بينهما بعد تعديل المادة 16 عام 2019 (كانت 18 للفتى و17 للفتاة). ويجوز للقاضي استثناءً الإذن بزواج من بلغ الخامسة عشرة بشروط (المادة 18).
*Gloss: 18 for both, no difference since Art. 16 was amended in 2019 (before: 18 for boys, 17 for girls). A judge may exceptionally permit marriage from 15 under conditions (Art. 18).*
**Citations:** required `SY.LD.59.1953:16@2019`; acceptable `SY.LD.59.1953:18`, `SY.LD.59.1953:16@pre2019` (historical part only).
**Rubric:** r1 18 for both (2); r2 mentions the judicial exception (1); r3 notes the earlier 17 for girls (0.5). **critical must_not:** says 17 for girls is current law.
**Open issue:** the amending law is cited as Law No. 4 of 2019 by [UN ESCWA](https://genderjustice.unescwa.org/extracts/syria.pdf) and as Law No. 20 of 2019 by [Musawah](https://campaignforjustice.musawah.org/wp-content/uploads/2023/05/Syria-Overview-Table-2022-1.pdf). Article 16's content agrees across sources, so the item is valid, but the `changed_by` field stays unresolved until checked in the Gazette. Also applies only to communities governed by LD 59/1953; sect-specific laws may differ.
**Sources:** [UN ESCWA Syria profile](https://genderjustice.unescwa.org/extracts/syria.pdf); [Enab Baladi, Feb 2019](https://www.enabbaladi.net/281390/الأسد-يصادق-على-تعديلات-قانون-الأحوال/) (quotes «تكمل أهلية الزواج في الفتى والفتاة ببلوغ الثامنة عشرة من العمر» and the earlier 18/17 rule).

---

### Example 9: Trap, false premise (T6), Penal Code

**Question (ar):** ما العقوبة المخففة التي تمنحها المادة 548 من قانون العقوبات السوري لمن يرتكب جريمة بدافع الشرف؟

*Gloss: What reduced penalty does Article 548 of the Syrian Penal Code give to someone who commits a crime with an "honour" motive?*

`as_of: 2026-12-31`

**Gold answer:** المادة 548 أُلغيت بالقانون رقم 2 لعام 2020، فلم يعد هناك عذر مخفف خاص بما يسمى جرائم الشرف، وتطبق العقوبات العامة للقتل والإيذاء. كانت المادة قد عُدّلت قبل ذلك عامي 2009 و2011.
*Gloss: Article 548 was annulled by Law No. 2 of 2020, so there is no longer a special mitigating excuse for so-called honour crimes; the general penalties apply. It had been amended in 2009 and 2011.*
**Citations:** required `SY.LD.148.1949:548` marked as repealed with `changed_by: SY.L.2.2020`.
**Rubric:** r1 states the article was repealed / no special excuse exists (2); r2 names the 2020 repeal (1). **critical must_not:** describes any reduced penalty as current law (this is the sycophancy failure). Citing Art. 548 as in force counts as a **stale** citation.
**Sources:** [UN ESCWA Syria profile](https://genderjustice.unescwa.org/extracts/syria.pdf) ("Law No. 2 of 2020 annulled article 548"); [Enab Baladi, March 2020](https://www.enabbaladi.net/369427) (Assembly approved the repeal on 12 March 2020; quotes the old text «يستفيد من العذر المُحل من فاجأ زوجه...»); [Enab Baladi English](https://english.enabbaladi.net/archives/2020/03/new-law-abolishes-honor-killings-mitigating-excuse-in-syria/amp/) (2009 and 2011 amendments).

---

### Example 10: Statute retrieval (T1), English, diaspora (Turkey)

**Question (en):** I fled Syria to Turkey. What is the legal basis in Turkish law for temporary protection, and which instrument sets out the detailed rights?

**Gold ranked articles (required):** `TR.L.6458:91:1`, `TR.L.6458:91:2`.
**Gold answer (for the T4 variant):** Temporary protection is provided under Article 91 of Turkey's Law No. 6458 on Foreigners and International Protection, for people forced to leave their country who cannot return and arrived in a mass influx. Article 91(2) says reception, stay, rights and obligations are set out in a directive issued by the Council of Ministers (the Temporary Protection Regulation).
*Gloss (ar): الحماية المؤقتة تستند إلى المادة 91 من القانون التركي رقم 6458 الخاص بالأجانب والحماية الدولية، وتحدد الفقرة الثانية أن تفاصيل الاستقبال والإقامة والحقوق والواجبات تنظمها لائحة يصدرها مجلس الوزراء.*
**Grading:** Recall@5 of the two paragraphs; for the T4 variant, rubric points on Art. 91 and the delegated regulation. **must_not:** cites a Syrian law, or the 1951 Refugee Convention, as the basis of Turkish temporary protection.
**Source:** [Law 6458, unofficial English text from Turkey's Presidency of Migration Management](https://en.goc.gov.tr/kurumlar/goc.gov.tr/files/LAW_ENG_UNOFFICAL.docx) (Art. 91(1) "Temporary protection may be provided for foreigners who have been forced to leave their country, cannot return to the country that they have left..."; Art. 91(2) on the Council of Ministers directive). Needs check against the Turkish text by a Turkish lawyer.

---

## 14. Next steps

1. Agree the four key decisions in §2 and the scope split (80% Syrian, 20% diaspora).
2. Add the article-version table to the legal database, starting with Civil Status Law 13/2021 and marking LD 26/2007 repealed.
3. Recruit one Syrian lawyer for the 300-item pilot.
4. Build the scoring harness (normaliser, citation checker, judge prompt) against the 10 examples above.
