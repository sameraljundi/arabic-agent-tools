# Related work: legal benchmarks reviewed for the Syrian law benchmark

Compiled 31 Dec 2026. Each entry: what it is, how it grades, and what we take from it.

## Correction to earlier notes

Earlier notes said every Arabic legal benchmark is Saudi. That is no longer accurate:
- **MizanQA** (Morocco) is an Arabic, expert-verified benchmark.
- A **Jordanian** QA dataset exists (LLM-generated, not a validated benchmark).
- A vendor blog (Haqq, "MENA legal AI benchmark") lists Syria among 11 jurisdictions but says its Syrian collection is small and unverified, and no results are published.

No benchmark built for Syrian law was found. A Syrian benchmark is still new, but we should describe it as "the first dedicated Syrian law benchmark", not "the first non-Saudi Arabic one".

## Arabic legal benchmarks

| Benchmark | Jurisdiction | Size and tasks | Grading | Lesson for us |
|---|---|---|---|---|
| [ArabLegalEval](https://arxiv.org/html/2408.07983v1) (ArabicNLP 2024) | Saudi Arabia (MoJ regulations, Board of Experts rules, Najiz FAQs) | ~10.6k synthetic MCQs; 79 filtered open QA pairs; 4 LegalBench tasks machine-translated to Arabic | MCQ accuracy; GPT-4 as a 0–5 similarity judge for QA | Synthetic MCQs are cheap but test recall of generated text, not legal practice. Judge scored answers lower when not in Arabic. Context in QA leaked the answer, so QA tested extraction. No retrieval task. Alternated generator models so no model was graded on its own questions. |
| [ALARB](https://arxiv.org/html/2510.00694v1) (ArabicNLP 2025) | Saudi commercial courts | 13,344 cases; verdict prediction (4 setups); article identification MCQ (1,159 per task) | GPT-4o judge with CORRECT / PARTIAL / INCORRECT; MCQ accuracy | Distractors from semantically similar articles are much harder than same-statute ones (best 77% vs >80%). Judge not human-validated; authors say the 3-point scale is too coarse. |
| [Saudi PDPL vs GDPR citation study](https://arxiv.org/pdf/2607.11127) (2026) | Saudi PDPL and EU GDPR | 120 bilingual items: direct retrieval, true/false premise, unanswerable traps | Automatic against gold article index; classes: correct, fabricated (real but wrong article), invented (out of range), repealed-article, sycophantic | Most relevant to us. GDPR direct-retrieval accuracy 94–100% vs PDPL 6.5–40%: reliability follows the jurisdiction, not the query language. 91% of fabrications were stated with high confidence, so self-reported confidence is useless as a filter. ~40% of wrong citations were within 3 articles of the right one. Regulation-only deadlines were misattributed to statute articles. |
| [MizanQA](https://arxiv.org/html/2508.16357v1) (2025–26) | Morocco | ~1,776 expert-verified Arabic MCQs, many with several correct options | Strict accuracy, F1-like partial credit, penalised partial match, calibration error | Multi-answer MCQs need penalised scoring. Models were weakest on Family Code and Criminal Law, the areas where local doctrine matters most. Closed-book only. |
| [Jordanian law QA](https://arxiv.org/pdf/2601.17364) (2025) | Jordan, 18 laws | ~6k GPT-generated QA-context triples | BLEU / ROUGE | Shows the failure mode to avoid: generated gold, light review, n-gram metrics that do not measure legal correctness. |
| [Haqq MENA benchmark](https://www.haqq.ai/ro/blog/mena-legal-ai-benchmark-scope-and-method) (vendor blog) | 11 MENA states incl. Syria | Small; scenario questions, source attribution, citation verification, out-of-jurisdiction traps | Deterministic exact match; string matching for open answers | Out-of-jurisdiction traps are a good idea for a diaspora product. Company claims, not independently verified. |

## General legal benchmarks

| Benchmark | Jurisdiction | Size and tasks | Grading | Lesson for us |
|---|---|---|---|---|
| [LegalBench](https://arxiv.org/pdf/2308.11462v1.pdf) (NeurIPS 2023) | Mostly US | 162 tasks from 40 contributors; six reasoning types: issue-spotting, rule-recall, rule-application, rule-conclusion, interpretation, rhetorical understanding | Balanced accuracy or F1; rule-application and rule QA graded by a law-trained person with answer guides | Use a reasoning-type taxonomy so scores say which skill fails. Lawyers contributing tasks gives realism. Authors note it only covers questions with objectively correct answers and has contamination risk. |
| [LawBench](https://ar5iv.labs.arxiv.org/html/2309.16289) (EMNLP 2024) | China (civil law) | 20 tasks at three levels: memorisation (article recitation, knowledge QA), understanding, application (article prediction, charge and sentence prediction, consultation) | Accuracy, F1, ROUGE-L for generation, log-distance for prison terms; reports abstention rate | Closest system to ours: a codified civil-law system where article recall matters. Article recitation was one of the hardest tasks (<30). Giving the article text often did not help, so retrieval alone is not enough. ROUGE-L is weak for legal quality. Brittle answer extraction; suspected contamination. |
| [LexGLUE](https://arxiv.org/pdf/2110.00976) (ACL 2022) | EU, ECHR, US | 7 tasks: ECtHR A/B, SCOTUS, EUR-LEX, LEDGAR, UNFAIR-ToS (classification), CaseHOLD (5-way MCQ) | Micro and macro F1 | A unified, versioned suite with fixed splits makes results comparable. Classification-heavy, so less relevant to a Q&A assistant. |
| [Hallucination-Free? (Magesh et al.)](https://arxiv.org/abs/2405.20362v1) (2024–25) | US | Preregistered query set against commercial legal RAG tools | Typology separating correct and grounded answers from hallucinations | Even RAG legal tools hallucinated on 17–33% of queries. Grade correctness and groundedness separately: a right answer with a citation that does not support it is still a failure. Preregister the query set. |

## Design lessons we carry over

1. **Grade citations separately from answers.** Check every cited article exists, supports the claim and was in force on the question's date (Saudi PDPL study, Magesh).
2. **Include traps and unanswerable items** so abstention can be measured (PDPL study, Haqq, LawBench abstention rate).
3. **Hard distractors from neighbouring or semantically similar articles** in MCQs (ALARB).
4. **No n-gram metrics for open answers.** Use per-item rubrics; LLM judges only after calibration against lawyers (ArabLegalEval, ALARB, Jordan dataset show the gaps).
5. **Separate closed-book, retrieval and open-book settings** so we know whether errors come from knowledge or retrieval (ArabLegalEval had no retrieval task; LawBench found article text alone did not fix errors).
6. **Lawyer-written, lawyer-reviewed gold** with a reasoning-type taxonomy (LegalBench), not LLM-generated gold.
7. **Hidden test set and contamination checks** (LegalBench, LawBench both flag leakage).
8. **Language parity checks**: same item in several languages, since a judge or model can behave differently by language (ArabLegalEval), while the PDPL study shows jurisdiction matters more than language.
