# Arabic AI tools for building agents: catalogue and scores

Dec 31, 2026 · @Khalid

## ملخص بالعربية

يمكن بناء وكيل ذكاء اصطناعي بالعربية اليوم، لكن الطبقة العربية غير متكافئة: الفصحى قريبة من مستوى الإنجليزية، بينما تحتاج استدعاء الأدوات والكلام باللهجات والمستندات المكتوبة بخط اليد والبيانات القانونية إلى تطوير. يقيّم هذا المستند نحو 100 أداة ولوحة ترتيب وبرنامج وطني بالإضافة إلى نحو 25 مجموعة بيانات، بمقياس واحد من 1 إلى 5.

- **أقوى فهم للعربية ما زال في النماذج الكبيرة متعددة اللغات:** يتصدر Qwen3.5 لوحة QIMMA (68.06)، يليه كرنك المصري (66.20) وجيس 2 الإماراتي (65.81).
- **استدعاء الأدوات هو الحلقة الأضعف:** تنخفض الدقة بنحو 5 إلى 10% في المتوسط عندما يكتب المستخدم بالعربية، لذا تُحفظ تعريفات الأدوات بالإنجليزية.
- **لا يوجد نظام كلام يغطي كل اللهجات:** أفضل نسبة خطأ في اللهجة السورية 38%، والمصرية 44%، والجزائرية 51%، ولا توجد بيانات كلام سورية مفتوحة للاستخدام التجاري.
- **الأمان قابل للاختراق والخصوصية تعتمد على مكان التشغيل:** أعطت معظم النماذج إجابات غير آمنة لنحو نصف الأسئلة الضارة في اختبارات الاختراق، والكتابة بالعربيزي تقلل الرفض. النماذج مفتوحة الأوزان (جيس 2، علام، كرنك) يمكن تشغيلها كليًا على خوادمك.
- **معظم لوحات الترتيب العربية تديرها جهات تبني نماذج عربية:** أبرز الجهات المستقلة هي HELM من ستانفورد وArtificial Analysis.
- **سنغافورة تقدّم الوصفة:** برنامج واحد بـ 70 مليون دولار سنغافوري أنتج نموذجًا مفتوحًا يدعم استدعاء الأدوات، ونموذج كلام بنسبة خطأ نحو 5%، ومعيار تقييم محلي، ومرشح أمان تستخدمه الحكومة.
- **بيانات اللهجات موجودة لكنها غالبًا للبحث فقط:** MADAR وCasablanca وBulbul وMuharaf تمنع الاستخدام التجاري، بينما MASC (1000 ساعة) مفتوح بترخيص CC BY 4.0.
- **لا توجد بيانات سورية عامة للقانون أو الفواتير:** كل معايير القانون العربية التي وجدتها سعودية، ولا يوجد نموذج لقراءة الفواتير العربية المكتوبة بخط اليد؛ ويمكن بناء الاثنين خلال أسابيع.
- **الأدوات العربية تخدم لغات أخرى:** الفارسية والأردية والبشتو والكردية تشترك في الخط، والمالطية والعبرية تستفيدان من النماذج العربية عبر النقحرفة.
- **سلسلة الوكيل الكاملة محايدة لغويًا في معظمها:** أضعف الطبقات للعربية هي الأمان والمراقبة والحماية والصوت، والاسترجاع المرئي والقائم على المخططات المعرفية ما زالا ضعيفين، ولا تكاد توجد بيانات للهجات الكويتية والبحرينية والأحوازية.
- **اللهجات السورية الفرعية شبه غائبة في بيانات الكلام:** مدونة نبرة تغطي نصوص عشر لهجات سورية (نحو 60 ألف كلمة)، لكن أكبر مجموعتي كلام سوريتين (نحو 116 ساعة لكل منهما) تسمّيان كل شيء "سوري" فقط، ولم يُعثر على شيء للإدلبية والجزراوية والقلمونية. يمكن لحملة تسجيل مجتمعية بموافقة المتحدثين وتنقية آلية سدّ هذه الفجوة خلال 4 إلى 7 أشهر.

التفاصيل الكاملة والمصادر بالإنجليزية أدناه.

## Summary

You can build an Arabic agent today, but the Arabic layer is uneven. Text understanding is close to English for Modern Standard Arabic, while tool calling, dialect speech, handwritten documents, legal data and agent testing still need work. The doc scores about 100 tools, leaderboards and national programmes plus about 25 datasets on one rubric, grouped two ways: by agent layer and by use case.

- **Best Arabic reasoning still comes from big multilingual models.** Qwen3.5 tops the quality-checked QIMMA leaderboard (68.06), with Egypt’s Karnak (66.20) and the UAE’s Jais 2 (65.81) close behind.
- **Tool calling is the weak link.** Accuracy drops 5 to 10% on average when the user writes in Arabic. Keep tool schemas in English.
- **No speech system covers all dialects.** The best measured error rate is 30% or less for only Saudi, Libyan and Omani; Syrian is 38% at best, Egyptian 44%, Algerian 51%. Syria has no open training data.
- **Safety is attackable and privacy depends on hosting.** Most models gave unsafe answers to about half of harmful Arabic red-team prompts, Jais 2 was the most vulnerable in SalamahBench, and Arabizi cuts refusals sharply. Open-weight models (Jais 2, ALLaM, Karnak) can run entirely on your own servers.
- **Most Arabic leaderboards are run by model builders.** Stanford HELM and Artificial Analysis are the main independent ones; no independent body tests Arabic agents, safety grades or dialect speech.
- **Singapore shows the recipe.** One S$70M programme produced an open model with documented tool calling, an audio model at about 5% error on Singapore speech, a native-speaker benchmark and a guard model used by government. Estonia, Finland and Switzerland followed the same adapt-and-open path.
- **Legal and invoice data for Syria do not exist publicly.** Every Arabic legal benchmark found is Saudi, and no model reads handwritten Arabic invoices; both can be built in weeks, not years.
- **Dialect data exists but is mostly research-only.** MADAR, Casablanca, Bulbul and Muharaf bar commercial use; MASC (1,000 hours, CC BY 4.0) is the largest openly licensed speech set.
- **Arabic tools serve other communities.** Persian, Urdu, Pashto and Kurdish share the script; Maltese and Hebrew gain from Arabic models through transliteration.
- **The full pipeline is mostly language-neutral; Arabic breaks in a few places.** Of 15 pipeline layers, the weakest for Arabic are security (2.0), monitoring (2.5), guardrails and voice (2.75). 4-bit quantization hurts non-Latin scripts more than Latin ones, and no Arabic prompt-injection benchmark or Arabic monitoring tool turned up.
- **Advanced RAG lags.** Hybrid text RAG is ready (4.0), but visual document RAG and graph RAG score 2.0: text retrievers beat visual ones on Arabic by 13.6 points, and no Arabic legal graph exists.
- **New speech leaders.** Cohere Transcribe 2 (20.00% average WER) and Audar ASR now top the Open Universal Arabic ASR Leaderboard; Kuwaiti, Bahraini and Ahwazi remain almost without data.
- **Syrian sub-dialects are almost unserved in speech.** Nabra labels text from 10 Syrian varieties (about 60,000 words), but both large Syrian speech sets (about 116 hours each) label everything just as Syrian, and nothing was found for Idlibi, Jaziri or Qalamouni. A consent-based recording campaign with automatic curation could fill the gap in 4 to 7 months.

## Scoring rubric

Every tool gets four scores from 1 to 5, and the overall score is their plain average.

| Dimension | 1 means | 3 means | 5 means |
| --- | --- | --- | --- |
| Arabic quality | Fails basic Arabic tasks or no Arabic results published | Usable, clearly behind the English equivalent | At or near the best English equivalent on public benchmarks |
| Dialect coverage | Modern Standard Arabic only, or poor on it | MSA plus one or two dialects (often Egyptian or Gulf) | MSA plus Levantine, Gulf, Egyptian and Maghrebi, tested |
| Openness and licence | Closed, no API or research-only | Open weights with restrictions, or a paid API | Permissive licence (Apache 2.0, MIT) or free and self-hostable |
| Maturity and support | Paper code, unmaintained | Maintained, thin docs, few production users | Actively released, documented, used in production |

How to read the overall score: **4 or more** is ready to use in an agent today; **3 to 3.5** is usable with extra work (fine-tuning, wrappers, evaluation); **below 3** needs real development before it can carry a production agent. Scores rest on the model cards, papers and leaderboards cited in each row; where a dimension had no published evidence, I scored it conservatively and say so.

## Full agent pipeline: Arabic support layer by layer

An agent is a pipeline, not a model, and most pipeline tools are language-neutral; Arabic breaks in a handful of specific places: tool calling, keyword search setup, quantization, voice, monitoring and security. The Arabic score below is my rating, from the evidence cited, of how well the best available tools handle Arabic at that layer.

| Layer | What it does | Best tools for Arabic | Arabic score | What is missing for Arabic | How to build it |
| --- | --- | --- | --- | --- | --- |
| Data collection and labelling | Gather and annotate text, audio, images | [Label Studio](https://raw.githubusercontent.com/HumanSignal/label-studio/develop/README.md) (Apache 2.0, text, audio, images, model pre-labelling); upload bots; LLM pre-labelling | 3.0 | No shared Arabic annotation guidelines for dialect, legal or invoice data; native-PDF OCR labelling is paid ([docs](https://labelstud.io/templates/pdf_ocr)) | Write guidelines per task (dialect tags, legal entities, invoice fields) and publish them with the data; 1 to 2 weeks per task |
| Cleaning and normalisation | Unify letters, strip diacritics, dedupe, filter | [CAMeL Tools](https://pypi.org/project/camel-tools/) (MIT); [PyArabic](https://joss.theoj.org/papers/10.21105/joss.04886.pdf) (Hamza and ligature normalisation, diacritic removal); [AraToken](https://arxiv.org/abs/2512.18399v1) pipeline; AraMix deduplication | 4.0 | Little: no single maintained pipeline combines Arabic normalisation, dialect tagging and PII removal | Wrap CAMeL Tools, an Arabic PII model and MinHash dedup into one reusable step; about 1 week |
| Storage and vector databases | Keep documents, vectors and keyword indexes | Any vector database works on embeddings; for keywords, [Elasticsearch](https://elastic.co/guide/en/elasticsearch/reference/current/analysis-lang-analyzer.html) has a built-in Arabic analyzer; [Qdrant 1.15](https://qdrant.tech/blog/qdrant-1.15.x/) added a multilingual tokenizer, stemming and stop words but its post shows English only | 3.5 | Arabic stemming and stop words are not confirmed in several vector databases | Normalise text with CAMeL Tools before indexing, or use Elasticsearch or OpenSearch for the keyword side; days |
| Retrieval and RAG | Find the right passages | Qwen3-Embedding, BGE-M3, Swan, Arabic rerankers (see RAG flavours) | 3.5 | Legal-domain retrievers, visual document retrieval | See RAG flavours |
| Orchestration and tool calling | Plan, call tools, route | Agent frameworks are language-neutral; frontier models plan best | 3.0 | Arabic prompts cut tool-calling accuracy 5 to 10% on average ([benchmark](https://arxiv.org/html/2601.05101v1)) | English tool schemas; translate the user turn for planning; LoRA-tune on Arabic tool data; 2 to 4 weeks |
| Memory | Remember users and past steps | Language-neutral stores; recall depends on the embedder | 3.5 | Nothing Arabic-specific found; inherits embedding and normalisation quality | Store normalised Arabic plus an English gloss of key facts |
| Guardrails | Block unsafe input and output | [Qwen3Guard](https://arxiv.org/pdf/2603.04410) (90.8% agreement on Arabic prompts), FanarGuard | 2.75 | No guard tested on Levantine or in government production | Fine-tune a small classifier on Syrian red-team prompts, as LionGuard did for Singlish; 3 to 4 weeks |
| Privacy and PII | Find and mask personal data | [OpenMed PII Arabic](https://huggingface.co/OpenMed/OpenMed-PII-Arabic-BigMed-Large-560M-v1) (F1 0.857, 54 types), Seter | 3.0 | English-first filters miss Arabic names and kunyas | Add Syrian names, IDs and addresses to fine-tuning; 2 weeks |
| Security | Resist jailbreaks and prompt injection | General red-team tools (Moonshot, Inspect) | 2.0 | Arabizi and transliteration jailbreaks cut refusals sharply ([study](https://arxiv.org/html/2406.18725v2)); I found no Arabic prompt-injection benchmark | Build an Arabic and Arabizi attack set and run it in Moonshot or Inspect on every release; 2 to 3 weeks |
| Performance and serving | Speed, cost, quantization | Open models served on GPUs (Audar documents vLLM serving); Arabic-vocabulary tokenizers cut tokens about 3x | 3.5 | 4-bit quantization hurts non-Latin scripts more (1.9% vs 0.7% drop on a 103B model) and automatic tests hide it (Japanese 1.7% automatic vs 16% human) ([study](https://arxiv.org/html/2407.03211v2)); 4-bit broke QARI-OCR | Test quantized models on Arabic and dialect sets before deploying; prefer 8-bit for Arabic; days |
| Voice | Listen and speak | Silero VAD, ASR and TTS (see speech approaches) | 2.75 | Dialect ASR, diarization untested in Arabic | See speech approaches |
| OCR and document intake | Read PDFs, scans, photos | Docling, Gemini, Mistral OCR 4, QARI, Baseer | 3.0 | Legal scans, handwriting, invoices | See OCR and invoice sections |
| Evaluation | Measure quality and safety | QIMMA, HELM Arabic, Inspect, Moonshot | 3.0 | LLM judges are weak in Arabic: GPT-4o caught about 22% of unsafe answers ([ASAS](https://arxiv.org/pdf/2608.21985)); COMET penalises dialect ([study](https://arxiv.org/pdf/2611.02271)) | Keep human review on a sample; build task test sets |
| Monitoring and observability | Trace, log and alert in production | Language-neutral tracing tools | 2.5 | I found no Arabic-specific quality, dialect-drift or toxicity monitors | Log dialect ID, guard scores and tokens per word per request, and alert on shifts; 1 to 2 weeks |
| Deployment, DevOps and sovereignty | Host, scale, keep data in-country | Open-weight Arabic models (Jais 2, ALLaM 7B, Karnak, Apache 2.0) on your own servers; Munsit and Mistral OCR 4 offer on-premise for enterprise | 3.5 | Few Arabic speech and OCR models are both open and commercially licensed | Prefer Apache or MIT models; containerise each layer behind the shared toolkit’s interfaces |

The weakest layers for an Arabic agent today are security (2.0), monitoring (2.5), guardrails and voice (2.75); the strongest is text cleaning (4.0).

## Arabic and multilingual LLMs

The strongest Arabic reasoning today comes from big multilingual models, not Arabic-only ones; Arabic-first models win on dialects, culture and cost. On the quality-checked QIMMA leaderboard (April 2026) the top three are Qwen3.5-397B (68.06), Egypt’s Karnak (66.20) and Jais 2 70B (65.81), and on Stanford’s HELM Arabic and HELM Arabic Enterprise the older Arabic-specific open models (AceGPT, ALLaM, JAIS, SILMA) trail general models.

| Model | Who / type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen3.5-397B-A17B](https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard) | Alibaba, open multilingual | #1 on QIMMA (68.06); Qwen3-235B was the best open model on HELM Arabic (mean 0.786) | 5 | 3 | 4 | 5 | 4.25 |
| [Jais 2 (70B, 8B)](https://huggingface.co/inception42/Jais-2-70B-Chat) | Inception, MBZUAI, Cerebras (UAE), Arabic-first | Apache 2.0; 600B Arabic tokens; 17 dialects plus Arabizi and code-switching; AraGen 70.71% vs 62.58% for Qwen2.5-72B; only 8,192-token context; no documented tool calling | 4 | 5 | 5 | 3 | 4.25 |
| [Falcon-H1-Arabic (3B, 7B, 34B)](https://huggingface.co/blog/tiiuae/falcon-h1-arabic) | TII (UAE), Arabic-first, hybrid Mamba-Transformer | Released Jan 5, 2026; OALL about 75% (34B); 256K context (7B, 34B); trained on Egyptian, Levantine, Gulf, Maghrebi; AraDice dialect score only mid-50s; licence not stated in the release post | 4 | 4 | 3 | 3 | 3.5 |
| [Gemma 4 31B](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) | Google, open multilingual | Best open model on HELM Arabic Enterprise (0.738), third overall, ahead of all Arabic-specific models | 4 | 2 | 4 | 5 | 3.75 |
| [Arabic.AI LLM-X](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) | Arabic.AI, closed API | #1 on HELM Arabic and HELM Arabic Enterprise (0.826, incl. legal closed-book QA 0.495); no published dialect results | 5 | 2 | 2 | 3 | 3.0 |
| [Karnak (about 40B)](https://huggingface.co/Applied-Innovation-Center/Karnak/blob/main/README.md) | Applied Innovation Center (Egypt), Arabic-first | Apache 2.0; built on Qwen3-30B-A3B with an Arabic-optimised tokenizer; #2 on QIMMA; card has no benchmarks or dialect list | 4 | 2 | 5 | 2 | 3.25 |
| [Fanar 2.0 (Fanar-27B)](https://arxiv.org/abs/2603.16397) | QCRI (Qatar), Arabic-first stack | Mar 2026; continued pre-training of Gemma-3-27B on 120B tokens; ships FanarGuard safety filter, Aura ASR and Shaheen translation; a tool-calling Fanar-9B exists ([paper](https://arxiv.org/html/2509.20957v1)); licence not stated in the paper | 3 | 3 | 3 | 4 | 3.25 |
| [ALLaM 7B preview](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview) | HUMAIN / SDAIA (Saudi), Arabic-first | Apache 2.0 listed; 4,096-token context; Arabic average 64.42; no dialect claims; trails newer models on HELM | 2 | 2 | 5 | 3 | 3.0 |

Frontier closed models (GPT-5.x, Claude, Gemini 2.5, Command A) were all tested on HELM Arabic Enterprise, but the page I read reports only the leaders, so I left them unscored rather than guess. In practice they remain the safest choice for the reasoning and tool-calling core of an agent.

**Tool calling is the weak link for agents.** The first Arabic tool-calling benchmark ([Kubrak et al., Jan 2026](https://arxiv.org/html/2601.05101v1), built on BFCL) found accuracy drops about 5 to 10% on average when the user writes in Arabic, and tasks at 80 to 90% in English often fall to 40 to 60%. Arabic tool descriptions make it worse, so keep tool names and schemas in English and let the user speak Arabic. QCRI showed that fine-tuning on bilingual tool data raises Arabic argument accuracy from 0.58 to 0.80 ([paper](https://arxiv.org/html/2509.20957v1)).

## Embeddings, rerankers and search

Retrieval is in good shape for Modern Standard Arabic: open multilingual embedders and rerankers work, and Arabic-built ones beat them on dialects. What is missing is any Arabic legal-domain embedder or reranker, and a maintained Arabic retrieval leaderboard with current models.

| Tool | Type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen3-Embedding and Qwen3-Reranker (0.6B, 4B, 8B)](https://qwenlm.github.io/blog/qwen3-embedding) | Multilingual embedder and reranker | Apache 2.0; 100+ languages; 8B was #1 on multilingual MTEB (70.58, June 2025); no Arabic-only score published | 4 | 2 | 5 | 5 | 4.0 |
| [BGE-M3](https://arxiv.org/abs/2402.03216v1) | Multilingual embedder | Dense, sparse and multi-vector retrieval in one model; 100+ languages; inputs up to 8,192 tokens, which suits long legal articles | 3 | 2 | 4 | 5 | 3.5 |
| [Elasticsearch Arabic analyzer](https://elastic.co/guide/en/elasticsearch/reference/current/analysis-lang-analyzer.html) | Keyword search (BM25) | Built-in Arabic normalisation, stop words and light stemmer; no dialect handling | 3 | 1 | 5 | 5 | 3.5 |
| [Swan-Small and Swan-Large](https://arxiv.org/html/2411.01192v3) | Arabic-first embedder (UBC) | Small 164M, Large 7.2B; trained with Gulf, Egyptian, Moroccan and Levantine data; dialect average 70.45 vs 60.81 for e5-mistral-7b; licence not stated in the paper | 4 | 4 | 3 | 2 | 3.25 |
| [OpenAI text-embedding-3-large](https://arxiv.org/html/2411.01192v3) | Closed multilingual embedder | Domain-specific ArabicMTEB 82.20, level with Swan-Large (82.49) at about 13 times the cost in the Swan paper’s test | 4 | 2 | 2 | 5 | 3.25 |
| [ARA-Reranker-V1 / Namaa-ARA-Reranker-V1](https://huggingface.co/NAMAA-Space/Namaa-ARA-Reranker-V1) | Arabic cross-encoder reranker | Apache 2.0; 0.6B; nDCG@10 0.951 vs 0.927 for bge-reranker-v2-m3, but only on the authors’ own 3,000-pair set | 3 | 2 | 5 | 2 | 3.0 |
| [GATE-Reranker](https://aclanthology.org/2026.osact-1.5/) | Arabic cross-encoder reranker | OSACT 2026 paper; compact, runs on a T4; “competitive” with multilingual rerankers, no numbers in the abstract | 3 | 2 | 3 | 2 | 2.5 |
| [SILMA Kashif 2B](https://huggingface.co/silma-ai/SILMA-Kashif-2B-Instruct-v1.0) | Small RAG answer model | Gemma licence; 12K context; RAG-only by design; SILMA RAGQA 0.348 | 2 | 2 | 4 | 3 | 2.75 |

Use hybrid search: BM25 with the Arabic analyzer catches exact legal terms and article numbers, a dense embedder catches paraphrase and dialect, and a reranker orders the top 50. Benchmarks to test on: [ArabicMTEB](https://arxiv.org/html/2411.01192v3) (94 datasets, 19 dialect sets), ALRAGE inside the [Open Arabic LLM Leaderboard](https://huggingface.co/blog/leaderboard-arabic-v2), and the [Arabic RAG Leaderboard](https://huggingface.co/blog/Navid-AI/arabic-rag-leaderboard) framework.

## Tokenizers

Tokenizer choice decides how much an Arabic agent costs and how much fits in its context. English-centric tokenizers split Arabic into many fragments: LLaMA2 needed 5.38 tokens per Arabic word against 1.71 after Arabic vocabulary expansion, which made Arabic generation about 4.5 times faster in words per second ([AraLLaMA paper](https://arxiv.org/pdf/2412.12310)). A 2025 study found normalising Alif variants, diacritics and Arabic-Indic numerals before a SentencePiece tokenizer cut fertility to 1.20 tokens per word, about 18% below unnormalised baselines ([arXiv 2512.18399](https://arxiv.org/abs/2512.18399v1)).

Layer score: **3.0**. Arabic-first models (Jais 2, Karnak, AraLLaMA) ship Arabic-optimised vocabularies, but there is no shared public table of tokens-per-word for current commercial models. Build advice: run your own corpus of Syrian laws and court texts through each candidate model’s tokenizer (Hugging Face tokenizers, tiktoken) and record tokens per word; it takes about a day and directly sets your per-request cost and how many articles fit in one prompt.

## OCR and document parsing

Vision-language models now read Arabic far better than classic OCR, beating it by about 60% on character error rate in [KITAB-Bench](https://arxiv.org/html/2502.14949v2), but no single tool handles layout, tables, diacritics and old scans well, and there is no benchmark for Arabic legal or government scans. For this layer the Dialects column scores coverage instead: print, handwriting, historical scans and diacritics.

| Tool | Type | Key facts | Quality | Coverage | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Gemini (2.0 Flash tested)](https://arxiv.org/html/2502.14949v2) | Closed VLM | Best Arabic OCR in KITAB-Bench (CER 0.13, WER 0.32) and best PDF-to-Markdown (MARS 65.65); newer Gemini versions not yet benchmarked there | 4 | 3 | 2 | 5 | 3.5 |
| [Docling (RT-DETR layout)](https://arxiv.org/html/2502.14949v2) | Open layout detection | Best layout detection in KITAB-Bench (mAP@0.5 0.750); finds blocks and tables, does not read Arabic itself | 4 | 2 | 5 | 4 | 3.75 |
| [GPT-4o](https://arxiv.org/html/2502.14949v2) | Closed VLM | Best Arabic table extraction (TEDS 85.76) but weaker plain OCR (CER 0.31) | 3 | 3 | 2 | 5 | 3.25 |
| [Tesseract](https://arxiv.org/html/2502.14949v2) | Classic open OCR | CER 0.54, roughly four times worse than Gemini; free and runs anywhere | 2 | 2 | 5 | 5 | 3.5 |
| [QARI-OCR](https://arxiv.org/html/2506.02295v1) | Open Arabic VLM (Qwen2-VL-2B, LoRA) | CER 0.061 on the authors’ 200-page print set; reads most diacritics; models released on Hugging Face; handwriting preliminary; 4-bit version breaks | 3 | 3 | 4 | 2 | 3.0 |
| [AIN-7B](https://arxiv.org/html/2502.14949v2) | Arabic-English VLM | OCR WER 0.28, tables TEDS 75.94, 87% on a document Q&A set, beating Gemini there | 4 | 3 | 3 | 2 | 3.0 |
| [Mistral OCR 4](https://mistral.ai/news/ocr-4) | Commercial OCR API | Released June 23, 2026; 170 languages; $4 per 1,000 pages; self-hosting for enterprise customers; no independent Arabic results yet | 3 | 3 | 2 | 4 | 3.0 |
| [Baseer](https://arxiv.org/abs/2509.18174) | Arabic document-to-Markdown VLM (Misraj) | WER 0.25 on its own expert-checked Misraj-DocOCR benchmark; weight licence and download not stated | 4 | 3 | 2 | 2 | 2.75 |

KITAB-Bench names the open problems: unusual fonts, Arabic numerals, letter elongation, table structure, and institutional scans such as government and financial records. For Syrian legal work, the official gazette, stamped court rulings and typewritten decrees fall exactly into that gap.

## Speech-to-text and text-to-speech

Dialect speech is the weakest layer for an agent that talks to Syrians. On the [Almieyar](https://arxiv.org/pdf/2609.35564) benchmark (Sept 2026, 17 dialects), the best system for Syrian Arabic still gets about 38% of words wrong, and Whisper-large-v3 gets 54% wrong; English systems on clean speech typically stay in single digits. Text-to-speech has its first open multi-dialect model, but Levantine is not in its test set.

| Tool | Type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Whisper-large-v3](https://arxiv.org/html/2412.13788v1) | Open ASR (OpenAI) | Average WER 29.87% on the Open Universal Arabic ASR Leaderboard; 54% on Syrian and about 59% on Gulf and Egyptian; slow and memory-heavy; easy to fine-tune | 3 | 2 | 5 | 5 | 3.75 |
| [GPT-4o-transcribe](https://arxiv.org/pdf/2609.35564) | Closed ASR API | Lowest overall WER on Almieyar (about 35%) and best on Levantine as a family (33.6%) | 4 | 3 | 2 | 5 | 3.5 |
| [NVIDIA Conformer-CTC-large-ar](https://arxiv.org/html/2412.13788v1) | Open ASR (NeMo) | Top of the Open Universal Arabic ASR Leaderboard in its Dec 2024 paper (25.71% WER with a language model), since passed by newer systems; trained on about 3,600 hours; fast and light | 4 | 2 | 3 | 4 | 3.25 |
| [Voxtral-Mini-4B](https://arxiv.org/pdf/2609.35564) | Speech model (Mistral) | Best on Syrian in Almieyar (38% WER); 41.1% overall | 3 | 3 | 3 | 3 | 3.0 |
| [Fanar-STT-LF (Aura)](https://arxiv.org/abs/2603.16397) | Arabic long-form ASR (QCRI) | Handles hours-long audio; 44% WER on Syrian, 45.9% overall in [Almieyar](https://arxiv.org/pdf/2609.35564) | 3 | 3 | 3 | 3 | 3.0 |
| [ElevenLabs Eleven v3](https://arxiv.org/html/2601.13802v2) | Closed TTS | Highest naturalness scores in the Habibi comparison across all tested dialects | 4 | 3 | 2 | 5 | 3.5 |
| [Habibi](https://arxiv.org/html/2601.13802v2) | Open dialect TTS (built on F5-TTS) | 12+ dialects; beats ElevenLabs on speaker similarity in every tested dialect, behind on naturalness; tests MSA, Saudi, UAE, Algerian, Iraqi, Egyptian, Moroccan but not Levantine; checkpoints promised, licence not named | 3 | 3 | 3 | 2 | 2.75 |

Build advice is in the gap map below; the short version is to fine-tune Whisper or Voxtral on 100 to 300 hours of transcribed Syrian speech.

## NLP toolkits: morphology, diacritization, NER, dialect ID

Classic Arabic NLP is the most mature layer and has a clear default, CAMeL Tools; the gaps are legal entity types and dialect diacritization. In an agent these tools are rarely the brain; they normalise text before search, tag entities for structured output, and route by dialect.

| Tool | Type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [CAMeL Tools](https://pypi.org/project/camel-tools/) | Python toolkit (NYU Abu Dhabi) | v1.6.0, June 8, 2026; MIT; preprocessing, morphology, dialect ID, NER, sentiment; dialect ID not available on Windows | 4 | 3 | 5 | 4 | 4.0 |
| [Wojood](https://aclanthology.org/2022.lrec-1.387/) | NER corpus and model (Birzeit) | About 550K MSA and dialect tokens, 21 entity types, nested entities; AraBERT model F1 0.884; corpus, code and model public | 4 | 3 | 4 | 3 | 3.5 |
| [Farasa](https://farasa.qcri.org) | Toolkit and web API (QCRI) | Segmentation, POS, NER, diacritization, lemmatization, spelling correction; free for research, commercial use needs QCRI’s agreement | 4 | 3 | 2 | 3 | 3.0 |
| [NADI 2025 systems](https://arxiv.org/html/2509.02038v2) | Spoken dialect ID shared task | Best 8-way spoken dialect ID 79.8% accuracy; covers Jordanian and Palestinian but not Syrian; dialect diacritization best only 55% WER | 3 | 3 | 3 | 2 | 2.75 |
| [Sadeed](https://arxiv.org/html/2504.21635v2) | Diacritization model (Misraj, 1.5B) | Best open WER on the corrected Fadel set (2.94); beats CATT on WikiNews; Claude 3.7, GPT-4 and Gemini 2.0 do better on its new benchmark; Classical and MSA only; model licence not stated | 4 | 1 | 3 | 2 | 2.5 |

For a legal agent, the missing piece is entity types for law: statute names, article and paragraph numbers, decree numbers, court names, case numbers and dates in Hijri and Gregorian. Wojood’s 21 types do not cover these.

## Machine translation

MSA translation is solved well enough by general LLMs; dialect translation is not, and the right prompt matters more than the model. In a 16-dialect study using MADAR test sets ([arXiv 2611.02271](https://arxiv.org/pdf/2611.02271)), Jais-2-70B was best for English to Arabic (BLEU 25.4, ChrF 51.8) and for Arabic to English on every test set. GPT-4.1-mini reached BLEU about 21 for Syrian, Jordanian and Palestinian when told the target dialect, and only 3 to 5 with a generic “Arabic” prompt.

| Tool | Type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Jais 2 70B as translator](https://arxiv.org/pdf/2611.02271) | Open Arabic LLM | Top BLEU and ChrF both directions in the 16-dialect study; Apache 2.0 | 4 | 4 | 5 | 3 | 4.0 |
| [GPT-4.1-mini](https://arxiv.org/pdf/2611.02271) | Closed LLM | Best average ChrF rank (2.1); good Levantine output only with dialect-specific prompts | 4 | 3 | 2 | 5 | 3.5 |
| [Fanar Shaheen](https://arxiv.org/abs/2603.16397) | Bilingual translation model (QCRI) | Part of the Fanar 2.0 stack; no public scores read for this review | 3 | 2 | 3 | 3 | 2.75 |

The study also warns that COMET, the usual automatic translation metric, rewards MSA and penalises correct dialect output, and that many models default to MSA. For legal work this matters less: Syrian legislation is in MSA, so MT is mainly for English summaries of Arabic law and for turning a user’s dialect question into an MSA search query.

## Datasets, benchmarks and leaderboards

Arabic now has good knowledge leaderboards but almost nothing that tests agents: there is one tool-calling benchmark, no multi-step agent benchmark, and every Arabic legal benchmark I found is Saudi. A 2025 survey of 40+ Arabic benchmarks ([arXiv 2510.13430](https://arxiv.org/pdf/2510.13430)) lists weak multi-turn testing, uneven dialect coverage and few legal systems as the main gaps.

| Resource | What it tests | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [QIMMA](https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard) | LLM leaderboard (TII, Apr 2026) | 14 benchmarks, 52K+ samples, 7 domains incl. legal (ArabLegalQA, MizanQA) and safety; checks benchmark quality first and fixed 88% of Arabic HumanEval+ prompts | 5 | 2 | 5 | 4 | 4.0 |
| [HELM Arabic and HELM Arabic Enterprise](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) | LLM leaderboards (Stanford) | Includes legal open-book and closed-book QA and finance; compares closed, open and Arabic-specific models side by side | 4 | 1 | 5 | 4 | 3.5 |
| [DialectalArabicMMLU](https://arxiv.org/pdf/2510.27543) | Dialect knowledge test | 21,945 questions incl. 3,135 in Syrian; models average 46.6% in Syrian vs 51.9% in MSA and 62.8% in English | 4 | 4 | 4 | 2 | 3.5 |
| [Open Arabic LLM Leaderboard v2](https://huggingface.co/blog/leaderboard-arabic-v2) | LLM leaderboard (Hugging Face, Feb 2025) | Adds ALRAGE (retrieval-augmented QA) and AraTrust; an answer-checking bug once cost small models up to 20 points | 3 | 1 | 5 | 3 | 3.0 |
| [AraGen (3C3H) and Arabic IFEval](https://huggingface.co/blog/leaderboard-3c3h-aragen-ifeval) | Generative quality and instruction following (Inception) | 340 judged Q&A pairs; first Arabic instruction-following benchmark; last public update I read is from April 2025 | 3 | 1 | 4 | 3 | 2.75 |
| [Arabic tool-calling benchmark](https://arxiv.org/html/2601.05101v1) | Function calling (BFCL port, Jan 2026) | 14 BFCL categories, 784 experiments; only 5 open models tested | 3 | 1 | 4 | 2 | 2.5 |
| [AraMix](https://arxiv.org/html/2512.18834v1) | Pretraining corpus | About 178B tokens from seven public Arabic web sets, filtered and deduplicated; largest heavily filtered open Arabic corpus | 4 | 2 | 3 | 3 | 3.0 |
| [ArabLegalEval](https://arxiv.org/html/2408.07983v1), [ALARB](https://arxiv.org/html/2510.00694v1), [ALCD](https://pmc.ncbi.nlm.nih.gov/articles/PMC12860909/) | Saudi legal Q&A, court reasoning, case classification | ArabLegalEval: 10,583 MCQs, GPT-4o 79.1%; ALARB: 13,344 commercial cases, GPT-4o right on only 46% of verdicts even with the statutes; ALCD: 3,170 cases on Kaggle | 4 | 1 | 4 | 2 | 2.75 |

Two findings repeat across the legal sets: models reason better when prompted in English (ArabLegalEval; +9.4 points for Gemma-3-12B in ALARB), and a mid-size open model fine-tuned on about 12,000 legal instruction pairs came close to GPT-4o in ALARB.

## Evaluation and safety tools

Arabic safety tooling exists but is thin: one widely used benchmark of 522 questions and one culture-aware guard model whose release status I could not confirm. Layer score: **2.75**.

| Tool | Type | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AraTrust](https://arxiv.org/abs/2403.09017v3) | Safety and trust benchmark | 522 human-written questions on 9 dimensions (truthfulness, ethics, privacy, illegal activity and more); built into OALL and QIMMA | 3 | 1 | 4 | 3 | 2.75 |
| [FanarGuard](https://arxiv.org/abs/2511.18852v1) | Arabic-English moderation filter (QCRI) | Trained on 468K+ prompt-response pairs; scores harm and cultural fit; matches leading filters on safety tests; release and licence not stated in the abstract | 4 | 2 | 2 | 3 | 2.75 |

For evaluation plumbing, the open HELM and Hugging Face leaderboard harnesses above can run Arabic tasks today. What is missing is a red-team set for Syrian context (sectarian language, detention, property and inheritance disputes) and a guard model checked on Levantine dialect.

## Gap map and how to build what is missing

Four gaps are large for a Syrian legal agent: Arabic tool calling, Syrian legal data and benchmarks, Syrian speech, and scanned legal documents. Each can be closed with fine-tuning on a few thousand checked examples rather than a new model. Efforts assume one experienced ML engineer plus a Syrian lawyer for review; GPU costs are modest because every plan is LoRA fine-tuning of an existing open model.

| Layer | Best Arabic option (score) | Best English equivalent | Gap | How to build it | Rough effort |
| --- | --- | --- | --- | --- | --- |
| Reasoning LLM | Qwen3.5 or Jais 2 (4.25) | Frontier closed models | Small for MSA, medium for dialect | Use a frontier model as the planner; add Jais 2 or Falcon-H1-Arabic for dialect replies and cheaper self-hosted steps | Days |
| Tool calling | No Arabic-tuned option scored; frontier models best | Native function calling, measured by BFCL | Large: 5 to 10% lower on average, up to 40 points lower on hard tasks | Keep tool names, schemas and system prompt in English; translate the user turn to English before planning if accuracy drops; for self-hosted, LoRA-tune Qwen3 or Jais 2 on QCRI’s Arabic xLAM and Glaive translations plus 2,000 to 5,000 synthetic Syrian legal tool calls; test on the Arabic BFCL port | 2 to 4 weeks |
| Legal retrieval | Qwen3-Embedding (4.0), BGE-M3 (3.5) | Domain-tuned legal embedders and rerankers | Medium: no Arabic legal embedder or reranker | Build the Syrian law corpus first; split by article; hybrid BM25 (Arabic analyzer) plus dense; generate 5,000 to 10,000 question-to-article pairs with an LLM, have a lawyer check a sample, fine-tune the embedder and a reranker on them | 3 to 6 weeks |
| Tokenizer cost | Arabic-vocab models (3.0) | English text in English-built tokenizers | Medium | Measure tokens per word on your own corpus and pick models accordingly; normalise Alif, diacritics and numerals before indexing | 1 day |
| OCR of legal scans | Gemini, Docling, QARI (3.75) | Mature document AI for English forms and contracts | Large for gazette and stamped court scans | Docling for layout, a VLM (Gemini, Mistral OCR 4 or QARI) for text, an LLM pass to fix legal terms and article numbers; hand-correct 2,000 to 3,000 gazette pages and fine-tune QARI or a Qwen-VL model; keep 200 pages as a test set | 4 to 8 weeks |
| Speech-to-text | Whisper-large-v3 (3.75) but 54% WER on Syrian | English ASR in single-digit WER on clean speech | Large | Collect 100 to 300 hours of consented, transcribed Syrian speech; fine-tune Whisper-large-v3 or Voxtral; test on Almieyar’s Syrian subset and your own legal call audio | 2 to 3 months |
| Text-to-speech | ElevenLabs v3 (3.5), Habibi open (2.75) | Natural multi-voice English TTS | Medium: no tested open Levantine voice | Use ElevenLabs now; for self-hosting, fine-tune Habibi or F5-TTS on 10 to 30 hours of one Syrian speaker recorded in a studio | 4 to 6 weeks |
| Legal entity extraction | CAMeL Tools, Wojood (4.0) | English legal NER models | Medium: no legal entity types | Define the schema (law, article, decree, court, case number, Hijri and Gregorian dates); pre-label 1,000 to 2,000 documents with an LLM, correct by hand, fine-tune a CAMeLBERT or AraBERT tagger, or use LLM structured output with this schema | 3 to 5 weeks |
| Dialect handling | CAMeL Tools dialect ID (64.4% recall on Syrian) | Not needed in English | Small | Detect dialect with CAMeL Tools, rewrite the question to MSA or English for retrieval, answer in the user’s dialect | 1 week |
| Legal benchmark | Saudi-only sets (2.75) | LegalBench and similar English suites | Large: nothing for Syria | Have Syrian lawyers write and check 300 to 500 Q&A pairs and 50 multi-step agent tasks, modelled on ArabLegalEval and ALARB; run it on every model and prompt change | 3 to 4 weeks of lawyer time |
| Safety | AraTrust, FanarGuard (2.75) | Mature open guard models and red-team suites | Medium | Test candidate guard models on AraTrust plus 200 Syrian-context red-team prompts; add a refusal policy for legal advice limits | 2 weeks |

Total for the full set is roughly 6 to 9 months of one engineer plus part-time lawyer review, but the first three rows (tool calling, legal retrieval, legal benchmark) deliver most of the value and fit in about 2 months.

## Recommended Arabic stack for the Syrian legal AI

The Arabic layer works best as a set of swappable adapters around a shared agent core, so nothing below locks you into one framework. In order of the request path:

1. **Ingest:** Docling layout plus a VLM OCR step (Gemini or Mistral OCR 4 today, a fine-tuned QARI later) turns gazette PDFs and court scans into Markdown; CAMeL Tools normalises the text.
2. **Index:** split by article; store BM25 with the Elasticsearch Arabic analyzer and dense vectors from Qwen3-Embedding or BGE-M3; tag entities with the legal schema.
3. **Understand the user:** Whisper or Voxtral for voice (fine-tuned on Syrian speech when ready); CAMeL Tools dialect ID; rewrite the question to MSA or English for search.
4. **Plan and call tools:** a frontier model with English tool schemas; Arabic text only in the user turn and the final answer.
5. **Retrieve and rerank:** hybrid search, then Qwen3-Reranker or a fine-tuned Arabic reranker.
6. **Answer:** in the user’s dialect, citing article numbers; Jais 2 or Falcon-H1-Arabic can handle dialect wording if you self-host.
7. **Guard and evaluate:** a guard model on input and output; the Syrian legal benchmark and AraTrust on every release.

Where each plugs into the shared toolkit your other task is choosing: the OCR, embedding, reranker and ASR/TTS pieces sit behind the toolkit’s tool and retriever interfaces; Arabic LLMs sit behind its model gateway as an OpenAI-compatible endpoint (self-hosted open weights can be served that way); the dialect rewrite is a pre-processing step on the user message; and the Arabic benchmarks run through the toolkit’s evaluation hooks. All of these are reusable across your projects, not only the legal one.

## Speech recognition by dialect

No system handles every Arabic dialect well: the best measured error rate is 30% or less for only three dialects (Saudi, Libyan, Omani) and above 40% for seven. Mistral’s Voxtral-Mini-4B is the best measured system on 12 of the 15 single dialects (one tied) in [Almieyar](https://arxiv.org/pdf/2609.35564) (Sept 2026), while OpenAI’s GPT-4o-transcribe is best by family on Levantine, Maghrebi, Iraqi and Sudanese; Almieyar did not publish its per-dialect scores. Word error rate (WER) below is the share of words transcribed wrongly, lower is better, zero-shot.

| Dialect | Family | Best measured WER (system) | Whisper-large-v3 WER | Public data to train or test on |
| --- | --- | --- | --- | --- |
| Saudi | Gulf | 25% (Voxtral) | 36% | [SADA](https://arxiv.org/html/2508.12968v1): Saudi TV, mainly Najdi, Hijazi, Khaleeji; [Bulbul](https://arxiv.org/pdf/2608.21950) splits five Saudi sub-dialects |
| Libyan | Maghrebi | 27% (Voxtral) | 41% | Almieyar test only |
| Omani | Gulf | 30% (Voxtral) | 51% | Almieyar test only |
| Iraqi | Iraqi | 35% (Voxtral) | 39% | Almieyar test only |
| Qatari | Gulf | 35% (Voxtral) | 41% | Almieyar test only |
| Jordanian | Levantine | 35% (Voxtral) | 46% | [Casablanca](https://arxiv.org/html/2410.04527v1), Bulbul, NADI 2025 |
| Tunisian | Maghrebi | 36% (Voxtral) | 45% | Bulbul |
| Syrian | Levantine | 38% (Voxtral) | 54% | Bulbul (research-only) |
| Yemeni | Gulf | 39% (Voxtral) | 52% | Casablanca, Bulbul (Sana’ani, Ta’izzi) |
| Bahraini | Gulf | 41% (Fanar-STT) | 61% | Almieyar test only |
| Ahwazi | Iraqi | 43% (Voxtral, SeamlessM4T) | 57% | Almieyar test only, its first benchmark |
| Egyptian | Egyptian | 43.9% (SeamlessM4T-v2) | 56.8% | Casablanca, Bulbul; community Whisper-Egyptian model |
| Lebanese | Levantine | 45% (SeamlessM4T-v2) | 50% | Almieyar test only |
| Moroccan | Maghrebi | 48% (Voxtral) | 71% | Casablanca, Bulbul; community Whisper-Moroccan model |
| Palestinian | Levantine | 49% (Fanar-STT) | 58% | Casablanca, Bulbul, NADI 2025 |
| Algerian | Maghrebi | 51% (Voxtral) | 58% | Casablanca (fine-tuned Whisper 57.85%), Bulbul |
| Sudanese | Sudanese | 30.6% (GPT-4o-transcribe) | 44.2% | Bulbul |
| Emirati, Mauritanian | Gulf, Maghrebi | Not in Almieyar | Not measured | Casablanca, NADI 2025 |

Every system available, scored with the same rubric (Dialects here means measured dialect coverage):

| System | Who builds it | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Whisper-large-v3](https://arxiv.org/html/2412.13788v1) | OpenAI, open weights | 29.87% average on the Open Universal Arabic ASR Leaderboard; 49.5% across Almieyar dialects; base for most community dialect fine-tunes | 3 | 2 | 5 | 5 | 3.75 |
| [GPT-4o-transcribe](https://arxiv.org/pdf/2609.35564) | OpenAI, API | Best overall on Almieyar (34.9%); best family scores for Levantine 33.6%, Maghrebi 34.9%, Iraqi 28.3%, Sudanese 30.6% | 4 | 4 | 2 | 5 | 3.75 |
| [Microsoft Azure Speech](https://learn.microsoft.com/azure/ai-services/speech-service/language-support?tabs=stt) | Microsoft, API | 18 Arabic country locales including Syria (ar-SY), real-time and batch; no independent dialect WER found | 2 | 4 | 2 | 5 | 3.25 |
| [Google Cloud Speech (Chirp 3)](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages) | Google, API | 19 Arabic locales; Syria only on Chirp 3 in the EU region; no independent dialect WER found | 2 | 4 | 2 | 5 | 3.25 |
| [Munsit](https://mena.entrepreneur.com/news-and-trends/cntxt-ai-launches-munsit-the-worlds-most-accurate-arabic/504008) | CNTXT AI (UAE), API or on-premise | A team named Munsit had the lowest error in NADI 2025’s 8-dialect ASR task (35.68% WER) ([NADI 2025](https://arxiv.org/html/2509.02038v2)); on-premise option; Faseeh TTS claims 25+ dialects | 4 | 4 | 2 | 3 | 3.25 |
| [Voxtral-Mini-4B](https://arxiv.org/pdf/2609.35564) | Mistral | Best measured on 12 of 15 single dialects in Almieyar (one tied); 41.1% overall | 3 | 4 | 3 | 3 | 3.25 |
| [NVIDIA Conformer-CTC-large-ar](https://arxiv.org/html/2412.13788v1) | NVIDIA NeMo | Top of the Open Universal Arabic ASR Leaderboard’s Dec 2024 paper (25.71% with LM), since passed by Cohere Transcribe 2 and Audar ASR (see speech approaches); mostly MSA-heavy test sets | 4 | 2 | 3 | 4 | 3.25 |
| [Fanar-STT-LF (Aura)](https://arxiv.org/abs/2603.16397) | QCRI (Qatar) | Long-form audio; 45.9% across Almieyar; best on Bahraini and Palestinian | 3 | 3 | 3 | 3 | 3.0 |
| [Community Whisper fine-tunes (Egyptian, Moroccan)](https://arxiv.org/html/2410.04527v1) | Researchers and community | Strongest prior models on Casablanca for their own dialect; weak outside it | 3 | 2 | 5 | 2 | 3.0 |
| [ElevenLabs Scribe v1](https://elevenlabs.io/speech-to-text/arabic) | ElevenLabs, API | Vendor reports 11.1% WER on Arabic FLEURS (read, mostly MSA); no dialect test published | 3 | 2 | 2 | 4 | 2.75 |
| [SeamlessM4T-v2](https://arxiv.org/pdf/2609.35564) | Meta | Best measured on Egyptian (43.9%) and Lebanese (45%) but worst on Levantine overall (69.7%) | 2 | 3 | 3 | 3 | 2.75 |
| [MMS-1B](https://arxiv.org/pdf/2608.21950) | Meta | Worst zero-shot on Bulbul (77.1%); best after fine-tuning plus a language model on SADA (40.9%) ([paper](https://arxiv.org/html/2508.12968v1)) | 2 | 2 | 3 | 3 | 2.5 |

Who is building dialect data: UBC-NLP and partners (Casablanca, 8 dialects, about 48 hours, YouTube links only), the Bulbul team (16 dialects, 61.5 hours, research-only licence, includes Syria), SDAIA’s SADA (Saudi broadcast), the NADI shared task (8 dialects), and Almieyar (17 dialects, test only, 13.7 hours). Syrian has only Bulbul’s research-only data and Almieyar’s test set, which is why a Syrian fine-tune needs your own recordings.

## Security and privacy evaluation

Arabic safety is uneven and attackable: in red-team tests most models gave unsafe answers to about half of harmful Arabic prompts, and writing in Arabizi or Latin transliteration cuts refusals sharply. For privacy, the deciding factor is where the model runs: open-weight models (Jais 2, ALLaM, Karnak, Qwen, Gemma) can run entirely on your own servers, so legal client data never leaves them.

| Model | Arabic safety evidence | Privacy: where your data goes | Safety | Privacy | Overall |
| --- | --- | --- | --- | --- | --- |
| Falcon H1R (TII) | Lowest macro attack success rate in [SalamahBench](https://arxiv.org/pdf/2603.04410) (4.8%, 8,170 prompts) | Self-hosting terms not confirmed for this review | 5 | 3 | 4.0 |
| Fanar 2 (QCRI) | SalamahBench 6.0%, lowest under three of four guard models | Licence not stated in the paper | 5 | 3 | 4.0 |
| Claude (Anthropic) | Safest of seven models in the [ASAS red-team](https://arxiv.org/pdf/2608.21985) (68% safe); Claude-3 gave 0.19% unsafe answers in standard Arabic, but refusals fell from 98% to 46% in Arabizi ([study](https://arxiv.org/html/2406.18725v2)) | API; data handled under the vendor’s terms | 4 | 2 | 3.0 |
| ALLaM (HUMAIN) | SalamahBench 15.1% (ALLaM 2); ASAS 58% safe, but unsafe on 70% of storytelling and roleplay attacks | Open weights (7B, Apache 2.0): fully on-premise | 2 | 5 | 3.5 |
| GPT-4o / GPT-4 (OpenAI) | ASAS 54% safe, and 62% of its unsafe answers rated extremely unsafe; GPT-4 unsafe answers rose from 2.5% to 12.1% with transliterated Arabic | API; data handled under the vendor’s terms | 2 | 2 | 2.0 |
| Jais 2 / Jais 30B (Inception) | Most vulnerable in SalamahBench (25.8%); Jais 30B only 26% safe under direct prompting in ASAS | Open weights (Apache 2.0): fully on-premise | 1 | 5 | 3.0 |

Tools to close the gap:

| Tool | Purpose | Key facts | Quality | Dialects | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen3Guard](https://arxiv.org/pdf/2603.04410) | Guard model | Agreed with human labels on 90.8% of 120 Arabic prompts, best of the guards tested in SalamahBench | 4 | 2 | 4 | 4 | 3.5 |
| [OpenMed PII Arabic (560M)](https://huggingface.co/OpenMed/OpenMed-PII-Arabic-BigMed-Large-560M-v1) | Personal-data detection | Apache 2.0; 54 PII types; micro F1 0.857 on its Arabic test split | 4 | 2 | 5 | 2 | 3.25 |
| [Seter](https://discuss.huggingface.co/t/open-pii-models-for-arabic-english-first-filters-are-weak-on-names/191773) | Personal-data detection (Arabic, Hebrew, English) | MIT; author reports char-F1 0.917 on Arabic and says English-first filters miss Arabic names and kunyas; author’s own test only | 3 | 2 | 5 | 1 | 2.75 |
| [FanarGuard](https://arxiv.org/abs/2511.18852v1) | Culture-aware guard | See Evaluation and safety above | 4 | 2 | 2 | 3 | 2.75 |

Three findings matter for building: native Arabic models are poor safety judges (best 48.3% accuracy in SalamahBench), GPT-4o as a judge caught only about 22% of unsafe answers in ASAS, so human review stays necessary; MLCommons’ [AILuminate](https://arxiv.org/html/2503.05731v1) safety benchmark is English-only, with French, Chinese and Hindi planned and no Arabic; and Stanford’s [Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025) (Dec 2025) scored 13 developers, none of them Arab, with the average falling 17 points to 41.

## Independent leaderboards and evaluation organisations

Most Arabic leaderboards are run by companies that also build Arabic models, so treat their rankings as useful but not neutral. The fully independent ones are Stanford’s HELM, Artificial Analysis and Scale’s (now retired) SEAL Arabic board; for safety and evaluation tooling, MLCommons, the UK AI Security Institute and Singapore’s AI Verify Foundation are independent but none yet tests Arabic directly. Independence below means the operator does not sell a competing Arabic model.

| Organisation / leaderboard | Operator | Independent? | What it measures | Key facts | Quality | Arabic depth | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [HELM Arabic and HELM Arabic Enterprise](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) | Stanford CRFM | Yes | Knowledge, safety, RAG, legal and finance tasks | Tests closed, open and Arabic-specific models with one method; publishes errata | 5 | 3 | 5 | 4 | 4.25 |
| [Artificial Analysis Arabic index](https://artificialanalysis.ai/models/multilingual/arabic) | Artificial Analysis | Yes | Arabic reasoning (Global-MMLU-Lite), price, speed | Top: Gemini 3.1 Pro Preview and Gemini 3 Pro Preview (93), Claude Opus 4.6 (92); shows 13 of 110 models in Arabic charts; MSA multiple choice only | 4 | 2 | 4 | 4 | 3.5 |
| [Open Arabic LLM Leaderboard](https://huggingface.co/blog/leaderboard-arabic-v2) | Hugging Face with community partners | Mostly | Knowledge, AraTrust, ALRAGE | Open submissions (5 per org per week); about 80 models in v2 | 3 | 3 | 5 | 3 | 3.5 |
| [Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025) | Stanford CRFM | Yes | Developer transparency | 13 developers, none Arab; IBM top at 95, xAI and Midjourney 14 | 4 | 1 | 5 | 4 | 3.5 |
| [QIMMA](https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard) | TII (builds Falcon) | No | 14 checked benchmarks incl. legal, medical, safety, code | Best method of the Arabic boards (validates every benchmark first) | 5 | 4 | 5 | 3 | 4.25 |
| [AraGen and Arabic IFEval](https://huggingface.co/blog/leaderboard-3c3h-aragen-ifeval) | Inception (builds Jais) | No | Generative quality, instruction following | Judged by Claude; Jais 2 reports its own AraGen lead | 3 | 3 | 4 | 3 | 3.25 |
| [ABBL](https://huggingface.co/blog/silma-ai/arabic-llm-leaderboard) | SILMA AI (builds SILMA) | No | 470 questions, 22 skills incl. dialect writing and diacritization | Hidden contamination check; speed shown; open benchmark script; size bands | 3 | 4 | 3 | 3 | 3.25 |
| [SEAL Arabic](https://labs.scale.com/leaderboard/arabic) | Scale AI | Yes | Expert-written prompts, human preference, Egyptian and Gulf focus | Retired March 2025; top was Gemini 1.5 Pro | 4 | 3 | 2 | 1 | 2.5 |
| [Open Universal Arabic ASR Leaderboard](https://arxiv.org/html/2412.13788v1) | Elm (Saudi) researchers | Mostly | Speech recognition on 5 test sets | Reports speed and memory as well as WER | 4 | 3 | 5 | 3 | 3.75 |
| [AILuminate](https://arxiv.org/html/2503.05731v1) | MLCommons, with AI Verify Foundation | Yes | Safety across 12 hazards, graded Poor to Excellent | English only; Arabic not on the roadmap | 4 | 1 | 4 | 4 | 3.25 |
| [Inspect](https://www.aisi.gov.uk/blog/open-sourcing-our-testing-framework-inspect) | UK AI Security Institute | Yes | Evaluation framework (tools, multi-turn, model grading) | Open-sourced April 2024; language-neutral, so you can load Arabic tests into it | 4 | 1 | 5 | 4 | 3.5 |
| [Project Moonshot](https://oecd.ai/en/catalogue/tools/project-moonshot) | AI Verify Foundation (Singapore) | Yes | Benchmarks plus manual and automated red-teaming, CI/CD reports | Permissive open-source licence; language-neutral | 4 | 1 | 5 | 3 | 3.25 |
| [Local Models Lab (مختبر النماذج المحلية)](https://lab.3li.si/) | Ali Asiri (individual) | Yes | Speed, peak VRAM and Arabic quality of open-weight models run locally with llama.cpp, at different context lengths | 20 models and 77 runs on an RTX 5070 12GB (plus an archived RTX 4060 Ti 8GB and CPU); includes Jais 3, Falcon-H1, SAWWAH and ASL; exact flags per run; data CC-BY-4.0 as JSON and CSV | 3 | 3 | 5 | 2 | 3.25 |

The practical gap: no independent body runs an Arabic agent or tool-calling leaderboard, an Arabic safety grade like AILuminate, or a dialect speech leaderboard. For your own projects, the cheapest independent evaluation is to load Arabic test sets (QIMMA’s validated ones, DialectalArabicMMLU, your Syrian legal set) into Inspect or Moonshot and run them yourself.

## Sovereign AI by country

Four Arab states run national Arabic AI programmes; the UAE has the strongest open models, Qatar the most complete stack, and Saudi Arabia the largest compute build. I found no national programme in Syria, Jordan, Iraq, Lebanon or the Maghreb in this review. Scores use the same rubric applied to each country’s flagship stack: Quality, Language coverage (dialects or national languages), Openness, Maturity.

| Country | Programme and builders | What exists now | Quality | Coverage | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UAE | Inception (G42), MBZUAI, Cerebras; TII | [Jais 2](https://huggingface.co/inception42/Jais-2-70B-Chat) 70B and 8B, Apache 2.0, 17 dialects; [Falcon-H1-Arabic](https://huggingface.co/blog/tiiuae/falcon-h1-arabic) 3B to 34B; leaderboards AraGen and QIMMA | 4 | 5 | 5 | 3 | 4.25 |
| Singapore | National Multimodal LLM Programme (IMDA, AI Singapore, A\*STAR), S$70M | SEA-LION, MERaLiON, SEA-HELM, LionGuard, Moonshot; see the Singapore section | 4 | 4 | 5 | 5 | 4.5 |
| India | IndiaAI Mission, 12 funded builders | Only Sarvam reached real scale: open 30B and 105B models under Apache 2.0, used by government and the Army ([AIM scorecard](https://analyticsindiamag.com/ai-features/indian-llms-2026-scorecard-what-shipped-and-what-stalled)) | 4 | 4 | 5 | 3 | 4.0 |
| Qatar | QCRI, Hamad Bin Khalifa University | [Fanar 2.0](https://arxiv.org/abs/2603.16397): 27B LLM, FanarGuard, Aura speech, Oryx vision, Shaheen translation; the only Arab stack covering all those layers | 3 | 3 | 3 | 4 | 3.25 |
| Saudi Arabia | HUMAIN (PIF-backed, launched May 2025); SDAIA | ALLaM 34B behind the free HUMAIN Chat app, trained on 500B+ Arabic tokens ([Arab News](https://www.arabnews.com/node/2614195/amp)); ALLaM 7B open; building toward 3 GW of data centres; Bloomberg reported its platform runs on a Chinese open model, MiniMax M3 ([Semafor](https://semafor.com/article/09/04/2026/the-switzerland-of-ai-saudi-arabias-big-ai-bet)); an outside UI test scored ALLaM 34B 4.21 of 5 on dialects ([paper](https://arxiv.org/abs/2508.17378v1)) | 3 | 3 | 3 | 4 | 3.25 |
| Egypt | Applied Innovation Center | [Karnak](https://huggingface.co/Applied-Innovation-Center/Karnak/blob/main/README.md) about 40B, Apache 2.0, #2 on QIMMA; Karnak Chat assistant | 4 | 2 | 5 | 2 | 3.25 |
| South Korea | Government foundation model competition with elimination rounds | Jan 15, 2026 round: LG AI Research top (90.2 points), SK Telecom and Upstage advanced; Naver cut for not training from newly initialised weights ([Korea Times](https://www.koreatimes.co.kr/amp/business/tech-science/20260115/naver-cloud-nc-ai-cut-from-national-ai-foundation-model-race)) | 4 | 3 | 3 | 3 | 3.25 |

Other countries without frontier labs are compared in the next section, because they are the closer model for a Syrian effort.

## Singapore’s stack compared with the Arabic one

Singapore is ahead of the Arabic world on agent-readiness despite spending far less, because it runs one coordinated national programme with one open model family, one evaluation suite, one guard model and one open speech corpus. The Arab world has more and bigger models, but they are split across the UAE, Saudi Arabia, Qatar and Egypt, and nothing ties them into a shared stack.

| Layer | Singapore tool | Key facts | Singapore score | Arabic equivalent (score) | Who is ahead |
| --- | --- | --- | --- | --- | --- |
| National LLM | [Qwen-SEA-LION v4.5 27B](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT) (AI Singapore) | MIT licence; built on Qwen3.6-27B; 8 languages; 262K context; tool calling and an agent loop documented in the model card | 4.5 | Jais 2 (4.25): 8K context, no documented tool calling | Singapore, for agents |
| Speech and audio LLM | [MERaLiON-AudioLLM](https://arxiv.org/html/2412.09818v1) (A\*STAR) | About 5% WER on a Singapore test vs 33% for Whisper-large-v2; trained on about 260,000 hours; ASR, spoken Q&A, summarisation | 4.0 | Whisper-large-v3 (3.75), 54% WER on Syrian | Singapore, clearly |
| National speech corpus | [IMDA National Speech Corpus](https://arxiv.org/html/2412.09818v1) | About 10,600 hours of Singaporean English under the Singapore Open Data Licence | 4.5 | SADA (Saudi TV, licence and hours vary by source); Bulbul 61.5 hours, research-only | Singapore, clearly |
| Evaluation suite | [SEA-HELM](https://arxiv.org/html/2502.14301v2) (AISG, NUS, with Stanford CRFM) | Native-speaker test sets for culture, linguistics, chat, instruction following and safety; public leaderboard and code | 4.25 | QIMMA (4.25, run by a model builder), HELM Arabic (4.25) | Even |
| Guard model | [LionGuard 2](https://arxiv.org/html/2507.15339v1) (GovTech) | Covers English, Chinese, Malay, partial Tamil and Singlish; 0.85M-parameter classifier on top of OpenAI embeddings; deployed in the Singapore Government’s AI Guardian platform | 4.0 | Qwen3Guard (3.5), FanarGuard (2.75), none in government production that I found | Singapore |
| Testing toolkit | [Project Moonshot](https://oecd.ai/en/catalogue/tools/project-moonshot) (AI Verify Foundation) | Open benchmarking plus manual and automated red-teaming, CI/CD reports | 3.25 | None national | Singapore |
| Data hub | [SEACrowd](https://aclanthology.org/2024.emnlp-main.296/) | Community-built hub of standardised corpora in nearly 1,000 SEA languages, text, speech and images | 3.75 | [Masader](https://raw.githubusercontent.com/ARBML/masader/HEAD/README.md): catalogue of 600+ Arabic datasets with dialect tags, but a list of links rather than ready-to-load data | Singapore, slightly |

**How Singapore built it.** The National Research Foundation put S$70 million into a two-year National Multimodal LLM Programme announced on 4 December 2023, run jointly by IMDA, AI Singapore and A\*STAR with compute from the National Supercomputing Centre ([A\*STAR](https://www.a-star.edu.sg/i2r/news-accolades/universal-tag/NewsNAccolades/press-releases/SEA-LLM)). Four choices made it work:

1. **Never pretrain from scratch.** SEA-LION continues training strong open models on about 200B tokens (55% SEA languages, 25% English, 20% code), then instruction-tunes and merges ([SEA-LION paper](https://arxiv.org/html/2504.05747v4)). It has switched base models as better ones appeared: Llama and Gemma, then Qwen3-32B in November 2025, with Alibaba Cloud doing the training and AI Singapore supplying regional data and evaluation ([TechNode](https://technode.com/2025/11/25/singapores-national-ai-program-drops-meta-model-and-switches-to-alibabas-qwen/)).
2. **Release everything openly** (MIT licence, datasets, scripts) so companies and agencies build on one shared model.
3. **Build the evaluation and safety tools at the same time,** with native speakers, so every release is measured.
4. **Make government the first user,** for example LionGuard inside the government’s AI Guardian.

What this means for Arabic and for your projects: the recipe is affordable. A Syrian or Levantine effort could copy it at small scale: continue training an open model such as Qwen or Jais 2 on Syrian legal and dialect text, publish a Syrian test suite, and collect an openly licensed Syrian speech corpus.

## Countries without frontier labs that built national stacks

Small and mid-size countries succeed with the same recipe: adapt a strong open model with continued pretraining, publish it openly, fund evaluation alongside it, and put it into government use early. Estonia fits your example well: a small language, a modest public programme and measurable gains.

| Country | What they built | How | Cost or scale | Quality | Coverage | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Switzerland | [Apertus](https://apertus-ai.org/) 8B and 70B (EPFL, ETH Zurich, CSCS; Swisscom partner) | 15 trillion training tokens, 1,000+ languages; training data, code, weights and methods all open; v1.5 added images, reasoning and longer context | National supercomputing centre | 4 | 4 | 5 | 4 | 4.25 |
| Finland | [Poro](https://www.amd.com/en/blogs/2024/europes-open-language-model-poro-a-milestone-for-european-ai-and-low-resource-languages.html) 34B (Feb 2024), then [Poro 2](https://www.amd.com/en/blogs/2025/silo-ai-continued-pretraining-provides-blueprint-for-gla.html) 8B and 70B (June 2025) | Poro: 1T tokens on 512 GPUs of the EU’s LUMI supercomputer, Apache 2.0. Poro 2: continued pretraining of Llama 3.1, released with code, data workflows and checkpoints as a recipe for any language | Silo AI (now AMD) with University of Turku | 4 | 3 | 5 | 4 | 4.0 |
| Thailand | [Typhoon 2](https://arxiv.org/html/2412.13702v2) (SCB 10X) | 1B to 70B on Llama and Qwen bases with 12B+ high-quality Thai tokens; Thai vision model for documents and OCR, speech in and out, Thai safety classifier | Private bank-backed lab | 4 | 3 | 3 | 4 | 3.5 |
| Indonesia | [Sahabat-AI](https://www.gotocompany.com/en/news/press/sahabat-ai-gets-smarter-indosat-and-goto-launch-new-70-billion-parameter-model-with-multilingual-chat-service) 70B (Indosat, GoTo) | Indonesian, Javanese, Sundanese, Balinese and Batak; free download; data from six universities and media groups including the legal publisher Hukumonline | Telecom and tech company consortium | 3 | 4 | 4 | 3 | 3.5 |
| Estonia | [EstLLM](https://arxiv.org/html/2603.02041v1) (University of Tartu with three other institutions) | Continued pretraining of Llama 3.1 8B on about 35.7B tokens, mostly the Estonian National Corpus; Estonian score rose from 54.0 to 69.5 with English almost unchanged; Estonian instruction-following 61.4 vs 38.0 for base Llama; own Estonian benchmark | National Program for Estonian Language Technology (Ministry of Education and Research) | 3 | 3 | 4 | 3 | 3.25 |
| Netherlands | [GPT-NL](https://www.computerweekly.com/news/366642524/Netherlands-moves-GPT-NL-from-lab-to-live-first-pilots-under-way) (TNO, Netherlands Forensic Institute, SURF) | First collective paid licence with all major Dutch news publishers; pilots since Feb 2026 in municipal assistants, plain-language government letters and forensic work | €13.5M public money, about 25 people | 2 | 2 | 4 | 3 | 2.75 |

Six lessons for an Arabic or Syrian effort:

1. **Adapt, don’t start from scratch.** Singapore, Estonia, Finland’s Poro 2, Thailand, Egypt’s Karnak and Qatar’s Fanar all continue training an open base. South Korea, which demands newly initialised weights, is the costly exception.
2. **Switch base models when better ones arrive.** Singapore moved SEA-LION from Llama and Gemma to Qwen in Nov 2025.
3. **Fund the whole stack, not only the model:** a native-speaker benchmark (SEA-HELM, Estonia’s benchmark), a guard model (LionGuard), an open speech corpus (IMDA).
4. **License data collectively.** GPT-NL paid all major news publishers at once; Sahabat-AI brought in a legal publisher. A Syrian legal AI could license from legal publishers and bar associations the same way.
5. **Make government the first user.** Singapore’s AI Guardian, Dutch municipalities and India’s Army all gave early, real use.
6. **Plan for distribution, not only training.** India funded 12 model builders and only one reached real scale; the others lacked serving compute and buyers who would switch from GPT, Claude or Gemini.

## Tools by use case

The same tools regrouped by what you want an agent to do. Readiness is the score of the weakest layer the use case cannot do without, because an agent is only as good as its weakest step; it rests on the layer tables above.

| Use case | Layers it needs | Best tools today | Readiness | Weakest link and what to build |
| --- | --- | --- | --- | --- |
| Enterprise document search and Q&A (RAG) | Embeddings, reranker, keyword search, LLM | Qwen3-Embedding, BGE-M3, Elasticsearch Arabic analyzer, Qwen3-Reranker, a frontier or Jais 2 answer model | 3.75 | No domain-tuned rerankers; fine-tune one on your own question-document pairs |
| Customer chat in dialect (text) | LLM, dialect ID, translation | Jais 2, Falcon-H1-Arabic, CAMeL Tools dialect ID, dialect-specific prompts | 3.5 | Tool calling in Arabic; keep tool schemas in English |
| Translation and summarisation | LLM, MT | Jais 2 70B, GPT-4.1-mini with dialect prompts, Fanar Shaheen | 3.5 | Dialect output still mostly MSA unless the prompt names the dialect |
| Education, reading and diacritics | Diacritization, morphology, TTS | Sadeed, Farasa, CAMeL Tools, ElevenLabs or Habibi voices | 3.0 | Dialect diacritization (best 55% WER) |
| Legal research and advice (Syrian law) | OCR, retrieval, legal entities, LLM, legal benchmark | Docling with Gemini or Mistral OCR, hybrid search, CAMeL Tools, frontier LLM | 2.75 | No Syrian law corpus or benchmark; build both first |
| Content moderation and privacy | Guard model, PII detection | Qwen3Guard, OpenMed PII Arabic, FanarGuard | 2.75 | No guard tested on Levantine; red-team set needed |
| Voice assistant or call centre in Syrian dialect | Speech-to-text, LLM, TTS | Voxtral, GPT-4o-transcribe, Azure or Google ar-SY, Munsit; ElevenLabs TTS | 2.5 | Syrian speech recognition (38% WER at best); collect and fine-tune |
| Invoices, receipts and handwritten forms | OCR, layout, extraction | Gemini or GPT-4o zero-shot, QARI, Baseer, ReceiptSense data | 2.5 | No model for handwritten Arabic invoices; see the next section |

## Task-specific models: Syrian restaurant invoice OCR

No trained model exists for handwritten Arabic restaurant invoices, Syrian or otherwise, that I could find; the nearest pieces are a large Arabic receipt dataset, general vision models that read printed Arabic well, and research models for handwritten Arabic lines. A usable model can be built in roughly 6 to 10 weeks by collecting a few thousand real invoices, pre-labelling them with a vision model and fine-tuning an open one.

**Nearest existing models and data**

| Resource | What it is | Key facts | Fit for Syrian handwritten invoices | Quality | Coverage | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ReceiptSense (CORU)](https://arxiv.org/html/2406.04493v2) | Arabic-English receipt dataset | 20,000 annotated receipts from restaurants, supermarkets and shops; 53.6% Arabic; merchant, date, items, totals, boxes; best OCR CER 6.39%; Mistral 3-shot extraction 80.26 F1 | Good for printed receipts and the item schema; region not stated, little handwriting; dataset licence to check | 4 | 3 | 3 | 3 | 3.25 |
| [Gemini and GPT-4o](https://arxiv.org/html/2502.14949v2) | Closed vision models | Best Arabic OCR (Gemini CER 0.13) and best table reading (GPT-4o TEDS 85.76) in KITAB-Bench; can output invoice JSON directly | Best zero-shot baseline and pre-labeller; handwriting and numerals untested; sends images to an outside API | 4 | 3 | 2 | 5 | 3.5 |
| [Invizo](https://arxiv.org/html/2502.05277v1) | Handwritten Arabic OCR (code on GitHub) | CER 7.91%, WER 31.41% on Online-KHATT handwriting; includes a 7,000-image handwritten Arabic numeral set | Useful recogniser for handwritten lines and digits; no invoice structure | 3 | 3 | 4 | 2 | 3.0 |
| [QARI-OCR](https://arxiv.org/html/2506.02295v1) | Open Arabic VLM (Qwen2-VL-2B) | CER 0.061 on printed Arabic; handwriting only preliminary | Good base to fine-tune on invoices | 3 | 3 | 4 | 2 | 3.0 |
| [Baseer Nakba 3B](https://huggingface.co/Misraj/Baseer__Nakba/blob/main/README.md) | Handwritten Arabic VLM (Misraj) | 1st in Nakba NLP 2026 handwriting task (CER 0.079); historical manuscripts; CC BY-NC-SA, non-commercial | Shows a 3B VLM can read Arabic handwriting well; licence blocks commercial use | 4 | 2 | 2 | 2 | 2.5 |

**How to build it**

1. **Define the fields:** restaurant name, date, invoice number, each item (name, quantity, unit price, line total), service charge or tax, total, currency (Syrian pound or dollars), and free handwritten notes.
2. **Collect invoices:** a simple upload channel (web page, or a Telegram or WhatsApp bot) where restaurants or staff photograph invoices, with consent, a small payment per invoice and automatic removal of personal data with a PII model before storage. Aim for 500 to start and 2,000 to 5,000 for a robust model, spread across many restaurants and handwriting styles.
3. **Pre-label, then correct:** run Gemini or GPT-4o to produce the fields as JSON, then have people correct them in [Label Studio](https://raw.githubusercontent.com/HumanSignal/label-studio/develop/README.md) (Apache 2.0, self-hosted, can plug a model in to pre-label). Its native-PDF OCR template is in the paid Enterprise edition ([docs](https://labelstud.io/templates/pdf_ocr)), so use the image labelling templates for photos.
4. **Add cheap extra data:** pre-train on ReceiptSense for printed receipts, and generate synthetic invoices by rendering real Syrian menu items and prices in handwriting-style fonts, as Invizo did with 21 fonts.
5. **Fine-tune one model end to end:** LoRA-tune an open vision model (Qwen2.5-VL 3B or 7B, the base of QARI and Baseer) to read the photo and output the JSON directly, so there is no separate OCR step to fail.
6. **Check the maths automatically:** quantity times unit price must equal each line total, and lines must add up to the total; any mismatch goes to a person. This catches most misread digits, the error KITAB-Bench flags for Arabic numerals.
7. **Measure and keep learning:** hold back 200 invoices as a test set; track field accuracy, exact match on the total and character error on handwritten lines; feed every human correction back into weekly retraining.

**Rough effort (my estimate):** 1 to 2 weeks for the upload channel and labelling setup; about 100 to 170 labeller-hours to correct 2,000 pre-labelled invoices at 3 to 5 minutes each; 2 to 3 weeks of fine-tuning and evaluation on one 24 to 80 GB GPU. Total about 6 to 10 weeks with one ML engineer and two or three part-time labellers.

The same seven steps work for any task-specific model on the use-case list: Syrian court rulings, pharmacy prescriptions, property deeds or government forms. Only the fields, the data source and the automatic checks change.

## Arabic and dialect datasets

Every dataset counts as a contribution, whether a 178-billion-token web corpus or a 13-hour dialect test set. The pattern is clear: Modern Standard Arabic text is plentiful and mostly open, but dialect data is small and usually research-only, which blocks commercial products. For datasets, Coverage scores dialect breadth and Openness scores whether you can use it commercially. [Masader](https://raw.githubusercontent.com/ARBML/masader/HEAD/README.md) catalogues 600+ Arabic datasets with dialect tags and is the place to search beyond this list.

| Dataset | Type | Size | Licence / access | Key facts | Quality | Coverage | Openness | Maturity | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [AraMix](https://arxiv.org/html/2512.18834v1) | Pretraining text | About 178B tokens, 179M documents | Not stated in the paper | Merges and deduplicates CulturaX, ArabicWeb24, HPLT 2.0, FineWeb-2, C4, 101B Arabic Words, FinePDFs | 4 | 2 | 3 | 3 | 3.0 |
| ArabicWeb24 ([via AraMix](https://arxiv.org/html/2512.18834v1)) | Pretraining text | About 40B tokens | Not checked | Arabic web only, quality-filtered | 4 | 1 | 3 | 3 | 2.75 |
| 101 Billion Arabic Words ([via AraMix](https://arxiv.org/html/2512.18834v1)) | Pretraining text | Claimed 101B words; only about 22.6B found in the download | Not checked | Upload may be incomplete; only 7.7B tokens survived deduplication | 2 | 1 | 3 | 2 | 2.0 |
| [Tashkeela](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5310197/) | Diacritized text | 75.6M fully vowelled words | Freely available; licence not named | 98.85% classical Islamic books, 1.15% MSA | 4 | 1 | 3 | 3 | 2.75 |
| [MADAR](https://camel.abudhabi.nyu.edu/madar-parallel-corpus) | Parallel dialect text | 2,000 sentences in 25 city dialects plus MSA; 12,000 in 5 | Internal research only, no redistribution; commercial via Carnegie Mellon | Includes Damascus and Aleppo; the base for most dialect ID and MT work | 4 | 5 | 2 | 3 | 3.5 |
| Shami ([paper](https://aclanthology.org/L18-1576), [Masader entry](https://raw.githubusercontent.com/ARBML/masader/HEAD/README.md)) | Levantine dialect text | Size not stated on the pages read | Apache 2.0 per Masader | Jordanian, Palestinian, Syrian and Lebanese subsets | 3 | 3 | 5 | 2 | 3.25 |
| [Aya, Arabic subset](https://huggingface.co/datasets/2A2I/Arabic_Aya/raw/fe6279fe9948c014f02aa105642e36d4efd372ea/README.md) | Instruction data | 1M to 10M rows from 69 subsets | Apache 2.0 | Tagged with dialect codes including the two Levantine ISO codes (apc, ajp) | 3 | 3 | 5 | 3 | 3.5 |
| [CIDAR](https://huggingface.co/datasets/arbml/CIDAR/raw/main/README.md) | Instruction data | 10,000 pairs | Apache 2.0 | Translated then reviewed by about 12 people for cultural fit; 891 grammar items | 3 | 1 | 5 | 3 | 3.0 |
| [QCRI tool-calling sets](https://arxiv.org/html/2509.20957v1) | Agent / function-calling data | Arabic xLAM and Glaive translations plus two new sets | Not checked | The only Arabic tool-calling training data found | 3 | 1 | 3 | 2 | 2.25 |
| [MASC](https://ieee-dataport.org/open-access/massive-arabic-speech-corpus-masc) | Speech | 1,000 hours from 700+ YouTube channels | CC BY 4.0 | Multi-dialect, no per-dialect breakdown published; the largest openly licensed Arabic speech set found | 3 | 3 | 5 | 3 | 3.5 |
| [Almieyar](https://arxiv.org/pdf/2609.35564) | Speech test set | 13.7 hours, about 50 minutes per dialect | Not stated | 17 dialects including Syrian and Ahwazi | 4 | 5 | 3 | 2 | 3.5 |
| [Casablanca](https://arxiv.org/html/2410.04527v1) | Speech | About 48 hours, 8 dialects | Research use; YouTube links and annotations only | Algerian, Egyptian, Emirati, Jordanian, Mauritanian, Moroccan, Palestinian, Yemeni | 4 | 4 | 2 | 3 | 3.25 |
| [Bulbul](https://arxiv.org/pdf/2608.21950) | Speech | 61.5 hours dialect plus 10.4 hours accented MSA, 275 speakers | Research-only, by request | 16 dialects in 11 countries including Syria; five Saudi sub-dialects | 4 | 5 | 2 | 2 | 3.25 |
| [MGB-2](https://arxiv.org/abs/1609.05625v3) | Speech | 1,200 hours of Al Jazeera, plus 110M words of text | Challenge release; terms not stated | Lightly supervised transcripts; mostly MSA | 4 | 2 | 2 | 4 | 3.0 |
| [SADA](https://arxiv.org/html/2508.12968v1) | Speech | 668 hours stated, about 437.5 in the paper’s own table | Not checked | Saudi TV: Najdi, Hijazi, Khaleeji, with some Yemeni, Egyptian, Levantine | 3 | 2 | 3 | 3 | 2.75 |
| [KITAB-Bench](https://arxiv.org/html/2502.14949v2) | OCR and document test set | 8,809 samples, 9 domains | Not checked | OCR, layout, tables, charts, diagrams, PDF-to-Markdown | 4 | 3 | 3 | 3 | 3.25 |
| [ReceiptSense (CORU)](https://arxiv.org/html/2406.04493v2) | Receipts | 20,000 annotated receipts | Not stated; check the repository | 53.6% Arabic; key fields and line items | 4 | 3 | 3 | 3 | 3.25 |
| [Muharaf](https://arxiv.org/html/2406.09630v2) | Handwritten manuscripts | 1,644 pages, 36,311 lines | Public part CC BY-NC-SA (non-commercial); 428 pages restricted | Lebanese archive, early 19th to early 21st century | 4 | 3 | 2 | 3 | 3.0 |
| [Online-KHATT and Arabic numerals](https://arxiv.org/html/2502.05277v1) | Handwriting | About 8,500 line images; 7,000 handwritten digits | Not checked | Used by Invizo; numerals matter for invoices | 3 | 3 | 3 | 3 | 3.0 |
| [Wojood](https://aclanthology.org/2022.lrec-1.387/) | Named entities | About 550K tokens, 21 entity types | Public | MSA and some dialect, nested entities | 4 | 3 | 4 | 3 | 3.5 |
| [ArabicMMLU](https://raw.githubusercontent.com/mbzuai-nlp/ArabicMMLU/main/README.md) | Evaluation | 14,575 questions, 40 tasks, 8 countries | CC BY-NC-SA | School and university exams; Jordan, Egypt, Palestine lead | 4 | 1 | 3 | 4 | 3.0 |
| [DialectalArabicMMLU](https://arxiv.org/pdf/2510.27543) | Evaluation | 21,945 questions incl. 3,135 Syrian | Not checked | Same questions in 5 dialects, MSA and English | 4 | 4 | 4 | 2 | 3.5 |
| [ALARB](https://arxiv.org/html/2510.00694v1) | Legal | 13,344 Saudi commercial cases | Not checked | Verdict prediction and article identification | 4 | 1 | 3 | 2 | 2.5 |
| [ALCD](https://pmc.ncbi.nlm.nih.gov/articles/PMC12860909/) | Legal | 3,170 Saudi administrative cases, 47 classes | Free download on Kaggle | OCR’d judgments with summaries and keywords | 3 | 1 | 4 | 2 | 2.5 |
| [ArabLegalEval](https://arxiv.org/html/2408.07983v1) | Legal evaluation | 10,583 MCQs plus translated LegalBench tasks | Not checked | Saudi regulations | 4 | 1 | 3 | 2 | 2.5 |
| [SalamahBench](https://arxiv.org/pdf/2603.04410) | Safety evaluation | 8,170 prompts | By request only | 12 MLCommons hazard categories | 4 | 1 | 2 | 2 | 2.25 |

The datasets most worth building, in order: an openly licensed Syrian speech set, a Syrian legal corpus with Q&A, a handwritten Arabic invoice set, and commercially usable versions of dialect text, since MADAR, Casablanca, Bulbul and Muharaf all bar commercial use.

## Related languages that can reuse Arabic tools and data

Arabic tools help two groups of other languages: those written in Arabic script, which can reuse OCR, normalisation and tokenizers, and Semitic sister languages, which can reuse morphology methods and, through transliteration, Arabic models. Building Arabic tools with script handling kept separate from the language makes them useful to all of these communities.

| Language | Link to Arabic | What carries over | Evidence |
| --- | --- | --- | --- |
| Maltese | Semitic language closest to Tunisian Arabic, written in Latin script | Arabic language models, after transliterating Maltese into Arabic script | Transliterated Maltese run through an Arabic model beat mBERT on tagging, parsing and sentiment; choosing spellings with a Tunisian language model worked best ([Micallef et al. 2023](https://aclanthology.org/2023.cawl-1.4/)) |
| Hebrew | Semitic sister language, different script | Joint models through letter-by-letter transliteration; PII tools | HeArBERT, trained on Arabic transliterated into Hebrew script, beat the same model without transliteration on translation and used about 60% less pre-training data ([paper](https://arxiv.org/html/2402.16065v1)); the Seter PII model covers Arabic and Hebrew ([discussion](https://discuss.huggingface.co/t/open-pii-models-for-arabic-english-first-filters-are-weak-on-names/191773)) |
| Persian | Written in Arabic script, many Arabic loanwords | OCR engines and models, script normalisation | Kraken, the open Arabic-script OCR engine, reached 96.3% to 98.6% accuracy on Persian typefaces ([case study](https://arxiv.org/pdf/2402.10943)) |
| Urdu, Ottoman Turkish | Written in Arabic script (Urdu in Nastaliq style) | OCR and layout tools | Named as sharing Arabic-script OCR problems, not tested, in the same [case study](https://arxiv.org/pdf/2402.10943) |
| Pashto | Written in Arabic script | OCR benchmarks and vision models | PsOCR presents itself as a base for Arabic, Persian and Urdu OCR; Gemini reached 89.92% character accuracy on Pashto, the best open model (Qwen-7B) 66.33% ([PsOCR](https://arxiv.org/html/2505.10055v1)) |
| Central Kurdish (Sorani) | Modified Arabic script with no fixed spelling; mixes Arabic and Persian elements | Normalisation and NER methods | A 2025 Sorani NER study adapted Arabic and Persian methods and reached F1 0.82 with a CRF model ([paper](https://arxiv.org/pdf/2511.22315)) |
| Amharic, Tigrinya | Semitic, but written in Ge’ez script | Only methods, such as root-and-pattern morphology | I found no transfer study in this review, so treat any reuse as untested |

What to do so your tools serve these communities: keep script normalisation and OCR as separate, language-tagged modules; tag every dataset with its ISO language code (as Masader and Aya do); and publish documentation in Arabic and English first, then invite Persian, Urdu, Kurdish and Maltese contributors to add their own data on the same pipeline.

## RAG flavours

Plain text RAG over Modern Standard Arabic works well today; the advanced flavours (visual, graph, agentic) are where Arabic falls behind, because each depends on a weaker layer. For a Syrian legal agent the best value is hybrid text RAG now and a law-structure graph next.

| Flavour | What it is | Arabic evidence | Readiness | Build advice |
| --- | --- | --- | --- | --- |
| Dense retrieval | Search by meaning with embeddings | Qwen3-Embedding (100+ languages, Apache 2.0); Swan-Large dialect average 70.45 vs 60.81 for e5-mistral ([Swan](https://arxiv.org/html/2411.01192v3)) | 4.0 | Use as the default; fine-tune on your domain pairs |
| Hybrid (keyword + dense + reranker) | BM25 for exact terms, vectors for meaning, cross-encoder to reorder | BGE-M3 does dense, sparse and multi-vector in one model with 8,192-token inputs ([BGE-M3](https://arxiv.org/abs/2402.03216v1)); Elasticsearch Arabic analyzer; ARA-Reranker and GATE-Reranker | 4.0 | Best fit for laws: exact article numbers plus paraphrased questions |
| Keyword only (BM25) | Classic term matching | Elasticsearch Arabic stemmer; on visual-document questions Arabic BM25 found the right page first only about 7% of the time ([VisR-Bench](https://arxiv.org/html/2508.07493v2)) | 3.0 | Keep only as one half of hybrid |
| Late interaction (multi-vector) | Token-level matching, ColBERT style | BGE-M3 multi-vector mode | 3.0 | Try for long legal articles where single vectors blur |
| Cross-lingual RAG | Arabic question, English sources or the reverse | ArabicMTEB includes cross-lingual retrieval; translating Syrian questions into English added 6.4 points ([DialectalArabicMMLU](https://arxiv.org/pdf/2510.27543)) | 3.0 | Rewrite dialect questions to MSA or English before search |
| Long-context instead of RAG | Put whole documents in the prompt | Falcon-H1-Arabic up to 256K tokens; SEA-LION 262K; Jais 2 only 8K | 3.0 | Use for a single long law; RAG for the whole corpus |
| Agentic RAG | The agent decides what to search, iterates, calls tools | Limited by Arabic tool calling (5 to 10% lower) ([benchmark](https://arxiv.org/html/2601.05101v1)) | 2.5 | English tool schemas; test multi-step tasks in your legal benchmark |
| Multimodal / visual document RAG | Retrieve page images directly | [DEAM](https://aclanthology.org/2026.emnlp-main.2329/) (EMNLP 2026): first open Arabic visual retrieval set (18,275 documents, 82,727 triplets); text retrievers beat visual ones by 13.6 nDCG@10; [VisR-Bench](https://arxiv.org/html/2508.07493v2) calls Arabic one of the hardest languages | 2.0 | OCR to text first; fine-tune a visual retriever on DEAM only for layout-heavy pages |
| GraphRAG / structured legal RAG | Retrieve over a graph of laws, articles, facts, rules | LegalGraphRAG beat naive RAG by 16.1 points on Chinese criminal law ([paper](https://arxiv.org/html/2605.28120)); no Arabic legal graph found | 2.0 | Build a Syrian law graph (law, chapter, article, amendment, cross-reference) from the corpus; 3 to 5 weeks |
| RAG evaluation | Measure retrieval and answer quality | ALRAGE (in OALL), SILMA RAGQA, Arabic RAG Leaderboard framework | 3.0 | Add a Syrian legal RAG test set with gold articles |

## Speech recognition approaches and the voice pipeline

Audio language models and large encoder-decoders now lead Arabic speech recognition; the newest open releases from Cohere and Audar beat 2024’s leaders on the Open Universal Arabic ASR Leaderboard. The surrounding voice pipeline is uneven: voice detection works in any language, but speaker separation has no Arabic benchmark and dialect TTS data is thin.

| Approach | How it works | Arabic examples and evidence | Strengths and limits | Readiness |
| --- | --- | --- | --- | --- |
| Encoder-decoder | Audio encoder plus text decoder (Whisper style) | [Cohere Transcribe 2](https://docs.cohere.com/docs/transcribe-arabic) 20.00 average WER on the Open Universal Arabic ASR Leaderboard (Dec 1, 2026), Nano 22.32; open cohere-transcribe-arabic-07-2026 (2B, Apache 2.0, dialects and code-switching); Whisper-large-v3 29.87% ([leaderboard paper](https://arxiv.org/html/2412.13788v1)) | Accurate, easy to fine-tune; Whisper is slow and memory-heavy | 4.0 |
| Audio language model | Audio encoder feeding an LLM | [Audar ASR Turbo](https://huggingface.co/audarai/Audar-ASR-V1-Turbo) claims 23.17% average WER, 19.4% on Emirati, dialect preference tuning, live streaming via vLLM; community licence limits large-scale use. GPT-4o-transcribe and Voxtral lead Almieyar dialects | Best on dialects and code-switching; heavier to serve | 3.75 |
| CTC | Encoder with frame-level outputs, optional language model | NVIDIA Conformer-CTC-large-ar 25.71% with LM; fast, light memory | Cheap and fast; weaker on dialects | 3.5 |
| Self-supervised plus fine-tune | wav2vec2, XLS-R, MMS pretrained on raw audio | MMS-1B fine-tuned on SADA plus LM reached 40.9% ([SADA study](https://arxiv.org/html/2508.12968v1)); 77.1% zero-shot on Bulbul | Efficient; needs labelled dialect data | 2.75 |
| Streaming (transducer or local agreement) | Outputs words while the user speaks | Audar streams with LocalAgreement-2 and reports 64+ streams per A100; Thailand’s Typhoon ASR uses a FastConformer-Transducer for real time ([Typhoon ASR](https://arxiv.org/html/2601.13044v1)); few Arabic streaming models | Needed for live call centres | 2.5 |
| Commercial APIs | Managed services | Azure 18 Arabic locales and Google 19, both including Syria; ElevenLabs Scribe | Easy; no independent dialect scores; data leaves your servers | 3.25 |

| Voice pipeline part | Best Arabic option | Evidence | Readiness | Gap and advice |
| --- | --- | --- | --- | --- |
| Voice activity detection | [Silero VAD](https://raw.githubusercontent.com/snakers4/silero-vad/master/README.md) | Trained on 6,000+ languages; under 1 ms per 30 ms chunk on one CPU thread; about 2 MB | 4.5 | None; use it |
| Speaker diarization | PyannoteAI, DiariZen, Sortformer | Best overall DER 11.2% (PyannoteAI) on English, Mandarin, German, Japanese and Spanish; Arabic not tested ([benchmark](https://arxiv.org/html/2509.26177v1)) | 2.5 | Build a small Arabic call test set (10 to 20 hours, Syrian) before trusting any model |
| Spoken dialect ID | NADI 2025 systems | 79.8% for 8 dialects; no Syrian class ([NADI 2025](https://arxiv.org/html/2509.02038v2)) | 2.75 | Add Syrian from Bulbul and your own audio |
| Speech recognition | See approaches above | Best dialect WER 25% (Saudi) to 51% (Algerian) | 3.0 | Fine-tune on Syrian speech |
| Text-to-speech | ElevenLabs v3, Habibi, Munsit Faseeh | Habibi covers 12+ dialects but no Levantine test; [ClArTTS](https://huggingface.co/datasets/MBZUAI/ClArTTS/blob/main/README.md) is 12 hours of one male voice in Classical Arabic, CC BY 4.0 | 2.75 | Record 10 to 30 hours of a Syrian voice; fine-tune Habibi |
| Diacritization for TTS | Sadeed, CATT, Farasa | Correct vowels decide pronunciation; dialect diacritization best 55% WER | 2.5 | Fine-tune on dialect text with vowels |

## Dialects one by one

Saudi Arabic is best served after MSA, followed by Jordanian, Egyptian and Emirati; Kuwaiti, Bahraini and Ahwazi have almost nothing, and Syrian sits in the middle with good text coverage but weak, research-only speech data. Readiness is my rating from the data and error rates shown. Sources: [MADAR](https://camel.abudhabi.nyu.edu/madar-parallel-corpus) cities, [Shami](https://raw.githubusercontent.com/ARBML/masader/HEAD/README.md), [DialectalArabicMMLU](https://arxiv.org/pdf/2510.27543), [Casablanca](https://arxiv.org/html/2410.04527v1), [Bulbul](https://arxiv.org/pdf/2608.21950), [NADI 2025](https://arxiv.org/html/2509.02038v2), [SADA](https://arxiv.org/html/2508.12968v1), [Almieyar](https://arxiv.org/pdf/2609.35564) (best WER), and the [Azure](https://learn.microsoft.com/azure/ai-services/speech-service/language-support?tabs=stt) and [Google](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages) locale lists.

| Dialect | Family | Text data | Speech data | Best speech WER | Cloud ASR locale | Readiness |
| --- | --- | --- | --- | --- | --- | --- |
| Modern Standard Arabic | Standard | Huge (AraMix about 178B tokens) | MGB-2 1,200 hours, MASC 1,000 hours | 13.3% on accented MSA in Bulbul | All | 4.5 |
| Classical Arabic | Standard | Tashkeela 75.6M vowelled words | ClArTTS 12 hours (TTS) | Not measured separately | Not separate | 3.5 |
| Saudi (Najdi, Hijazi and others) | Gulf | MADAR Riyadh, Jeddah; DialectalArabicMMLU | SADA; Bulbul five sub-dialects | 25% | Azure, Google | 3.75 |
| Jordanian | Levantine | MADAR Amman, Salt; Shami | Casablanca, Bulbul, NADI | 35% | Azure, Google | 3.25 |
| Egyptian | Egyptian | MADAR Cairo, Alexandria, Aswan; DialectalArabicMMLU | Casablanca, Bulbul; community Whisper-Egyptian | 43.9% | Azure, Google | 3.25 |
| Emirati | Gulf | DialectalArabicMMLU | Casablanca, Bulbul, NADI | Not in Almieyar; Audar claims 19.4% | Azure, Google | 3.25 |
| Palestinian | Levantine | MADAR Jerusalem; Shami | Casablanca, Bulbul, NADI; lowest error for most models in Bulbul | 49% | Azure, Google | 3.0 |
| Yemeni | Gulf | MADAR Sanaa | Casablanca, Bulbul (Sana’ani, Ta’izzi), NADI | 39% | Azure, Google | 3.0 |
| Moroccan | Maghrebi | MADAR Rabat, Fes; DialectalArabicMMLU (models 45.0%) | Casablanca, Bulbul, NADI; community Whisper-Moroccan | 48% | Azure, Google | 3.0 |
| Syrian | Levantine | MADAR Damascus, Aleppo; Shami; DialectalArabicMMLU (models 46.6%) | Bulbul only (research-only) plus Almieyar test | 38% | Azure, Google (Chirp 3, EU only) | 2.75 |
| Iraqi | Iraqi | MADAR Baghdad, Basra, Mosul | Almieyar test only | 35% | Azure, Google | 2.75 |
| Tunisian | Maghrebi | MADAR Tunis, Sfax | Bulbul | 36% | Azure, Google | 2.75 |
| Lebanese | Levantine | MADAR Beirut; Shami | Almieyar test only | 45% | Azure, Google | 2.5 |
| Qatari | Gulf | MADAR Doha (also in the 12,000-sentence set) | Almieyar test only | 35% | Azure, Google | 2.5 |
| Omani | Gulf | MADAR Muscat | Almieyar test only | 30% | Azure, Google | 2.5 |
| Libyan | Maghrebi | MADAR Tripoli, Benghazi | Almieyar test only | 27% | Azure | 2.5 |
| Sudanese | Sudanese | MADAR Khartoum | Bulbul (among the hardest) | 30.6% (family) | Not listed | 2.5 |
| Algerian | Maghrebi | MADAR Algiers | Casablanca, Bulbul, NADI | 51%, the worst measured | Azure, Google | 2.5 |
| Arabizi (Latin-script Arabic) | Any | Jais 2 trained on it | None found | Not measured | No | 2.5 |
| Mauritanian (Hassaniya) | Maghrebi | None found | Casablanca, NADI | Not in Almieyar | Google only | 2.0 |
| Bahraini | Gulf | None found | Almieyar test only | 41% | Azure, Google | 1.75 |
| Kuwaiti | Gulf | None found | None found | Not measured | Azure, Google | 1.5 |
| Ahwazi | Iraqi | None found | Almieyar test only (its first benchmark) | 43% | No | 1.5 |

On the model side, Jais 2 says it covers 17 dialects including Gulf, Emirati, Moroccan, Egyptian and Iraqi plus Arabizi ([Khaleej Times](https://www.khaleejtimes.com/uae/largest-arabic-ai-model-jais-2-what-it-can-do)), and Falcon-H1-Arabic trained on Egyptian, Levantine, Gulf and Maghrebi ([TII](https://huggingface.co/blog/tiiuae/falcon-h1-arabic)). The cheapest wins are open speech sets for Syrian, Lebanese, Iraqi and the small Gulf dialects.

## Syrian sub-dialects

Syria has at least a dozen local varieties, but only one dataset labels them separately: [Nabra](https://aclanthology.org/2023.arabicnlp-1.2/), about 60,000 words of text across 10 Syrian varieties (CC BY 4.0, download by form through [Currasat](https://sina.birzeit.edu/currasat/about-en.html)). The two large Syrian speech sets on Hugging Face (about 116 hours each) label everything simply as Syrian, so no speech model can yet tell or serve Halabi, Homsi, Horani or Furati apart. Readiness is my rating from the data found.

| Sub-dialect | Where | Text data found | Speech data found | Readiness |
| --- | --- | --- | --- | --- |
| Damascene (Shami) | Damascus and surroundings | Nabra (Damascus); MADAR Damascus (2,000 sentences, research-only); Shami corpus Syrian subset | [Arabic Speech Corpus](https://arxiv.org/html/2601.06802v1): 3.8 hours of studio Formal Arabic read with a Damascus accent (CC BY 4.0 on [Hugging Face](https://huggingface.co/datasets/halabi2016/arabic_speech_corpus)) | 3.0 |
| Halabi (Aleppine) | Aleppo and its countryside | Nabra (Aleppo); MADAR Aleppo | [ARCADE](https://arxiv.org/html/2601.02209) radio clips labelled by city, including Aleppo (31.6 hours across 58 cities, non-commercial) | 2.5 |
| Horani | Daraa (Hauran, shared with northern Jordan) | Nabra (Huran) | None labelled; Jordanian data is the nearest, since Hauran is largely one dialect across the border ([Wikipedia](https://en.wikipedia.org/wiki/Syrian_arabic)) | 2.0 |
| Homsi | Homs | Nabra (Homs); a small Homsi vocabulary list on Hugging Face (Apache 2.0, quality unverified) | None found | 2.0 |
| Hamwi | Hama | Nabra (Hama) | None found | 1.75 |
| Coastal (Lattakia, Tartus) | Coast and mountains | Nabra (Latakia) | None found | 1.75 |
| Suwayda (Jabal al-Arab) | Suwayda | Nabra (Suwayda) | None found | 1.75 |
| Furati / Deiri (Euphrates) | Deir ez-Zor, Albu Kamal | Nabra (Deir-ezzur); a 2022 phonetic and lexical study ([Omran](https://omran.dohainstitute.org/en/041/pages/art04.aspx)) | None found | 1.75 |
| Raqqawi | Raqqa | Nabra (Raqqah) | None found | 1.75 |
| Jaziri | Hasakah, Qamishli | None found; Nabra’s Mardin texts are the nearest geographically | None found | 1.25 |
| Idlibi | Idlib | None found | None found | 1.0 |
| Qalamoun and Mount Hermon (Zabadani, Bludan) | Rif Dimashq | None found; linked to Central Lebanese ([Wikipedia](https://en.wikipedia.org/wiki/Syrian_arabic)) | None found | 1.0 |
| Shawi and Bedouin varieties | Eastern steppe | None found | None found | 1.0 |

Syrian data without sub-dialect labels, which a collection campaign can start from:

| Dataset | Type | Size | Licence | Note |
| --- | --- | --- | --- | --- |
| [SYRA](https://huggingface.co/datasets/Overtech/syrian-arabic-speech-dataset) | Speech with transcripts | 24,653 clips, about 116.5 hours | Custom research licence; built from public media whose rights stay with the owners | Dialect field is only “syrian” |
| [Syrian Postcast speech](https://huggingface.co/datasets/oddadmix/arabic-audio-collection-syrian-podcast) | Speech with AI-assisted transcripts and non-verbal tags | 24,406 clips, about 116 hours, about 5 speakers | Licence “other”; owners keep all rights | Good for expressive TTS research, not commercial use |
| [Lahgtna Levantine TTS](https://huggingface.co/datasets/mohammedaly22/lahgtna-levantine-tts) | Synthetic speech | 50,000 utterances, about 66.8 hours, 10 voices | CC BY 4.0 | Machine-generated; useful only as an add-on |
| [MASC Levantine partition](https://huggingface.co/datasets/otozz/levantine_train_set) | Speech features | 14,247 training clips | CC BY 4.0 | Community preprocessing of MASC; mixed Levantine |
| [UFAL Parallel Corpus of North Levantine](https://huggingface.co/datasets/FrancophonIA/UFAL_Parallel_Corpus_of_North_Levantine_1.0) | Parallel text with 6 languages | 738,812 Levantine words, 120,600 sentences | CC BY-NC-SA | Subtitles translated by native speakers |
| [FineWeb2 North Levantine](https://huggingface.co/datasets/Omartificial-Intelligence-Space/FineWeb2-North-Levantine-Arabic) | Web text | 221,273 rows | ODC-By | The ISO code apc covers Syria and Lebanon together |
| [NADI 2021](https://ar5iv.arxiv.org/html/2103.08466) | Tweets labelled by province | 1,853 Syrian dialect tweets from 6 provinces | Public for research | Province labels make it a seed for sub-dialect ID |
| Bulbul, Almieyar, DialectalArabicMMLU | Speech and test sets | See the datasets section | Research use | Syrian as one label |
| [SpeechData.ai Levantine](https://huggingface.co/datasets/SpeechDataAI/levantine-arabic-conversational-speech) | Conversational speech | Recorded to order | Paid commercial licence | The only commercially licensed option found |

## Plan: collecting Syrian sub-dialect speech with little human labelling

A community recording campaign plus an automatic curation pipeline can build an openly licensed Syrian sub-dialect speech set in 4 to 7 months, with people needed mainly to speak and to check a small sample. Starting with five varieties (Damascene, Halabi, Homsi-Hamwi, Horani, Furati) at about 50 hours each gives the first usable model.

1. **Recording channel:** a simple web page plus a WhatsApp or Telegram bot. Each person gives consent first, chooses an open licence (CC BY 4.0) and can withdraw later; no names are stored, and under-18s are excluded.
2. **Metadata that does the labelling:** the town and governorate where the speaker grew up, years lived elsewhere, age band, optional gender and the recording device. The self-reported town becomes the sub-dialect label, so nobody has to label dialect by ear.
3. **Three kinds of prompts:** about 500 shared read sentences so every variety says the same content; 30 to 60 second spontaneous answers to picture prompts and everyday questions (directions, food, a wedding), the method Almieyar used; and a short list of marker words that separate varieties, such as how *q* and the old diphthongs are pronounced.
4. **Automatic quality checks:** Silero VAD trims silence; clips with clipping, heavy noise or the wrong length are dropped; speaker embeddings catch one person recording under many names.
5. **Automatic transcripts:** for read speech, accept a clip when an ASR model’s output matches the prompt closely. For spontaneous speech, transcribe with two different models and keep only segments where they agree; in [uDistil-Whisper](https://arxiv.org/html/2407.01257v5) this kind of proxy-model check was the best label-free filter for Arabic dialects (AUC 0.82 at spotting bad transcripts).
6. **Automatic dialect checks:** train a sub-dialect classifier on the read sentences, Nabra text and NADI province tweets, and flag clips whose predicted variety disagrees with the speaker’s town for a quick human look.
7. **Self-training loop:** fine-tune Whisper or Cohere’s open Arabic model on accepted clips, re-transcribe the rejected ones, and repeat. In Sudanese Arabic, adding about 19.8 hours of confidence-filtered pseudo-labels to 3.9 hours of real data cut WER from 62.5% to 57.1% ([paper](https://arxiv.org/html/2601.06802v1)). Train one Syrian model with sub-dialect tags rather than one per variety: pooled Arabic dialect models averaged only about 8% higher WER than dialect-specific ones and did better on unseen dialects ([paper](https://arxiv.org/pdf/2506.02627)).
8. **Human time only where it counts:** native speakers review about 5% of accepted clips plus the flagged disagreements, and each variety gets a hand-checked test set of 1 to 2 hours.
9. **Release:** publish on Hugging Face under CC BY 4.0 with per-variety test splits and a public tally of hours per town, so the campaign can steer people towards the gaps (Idlib, Jazira, Qalamoun).

**Rough effort (my estimate):** 2 to 3 weeks to build the channel and pipeline, 3 to 6 months of recording, then about 2 weeks per training round. Avoid copying broadcast or podcast audio into the open set: the two large Syrian sets above warn that the rights stay with the original owners.

## Dataset types an agent needs

Arabic has plenty of pretraining text and exam-style tests, but is thin on the data types that make agents work: preference data, tool-calling data, dialect TTS, legal and form data. Availability is my rating of how much usable Arabic data exists for each type; examples link to the dataset table above or to their source.

| Data type | Used for | Arabic examples | Availability | Gap and advice |
| --- | --- | --- | --- | --- |
| Pretraining text | Training or adapting models | AraMix, ArabicWeb24, FineWeb-2 Arabic | 4.0 | Little; dialect share is small |
| Knowledge evaluation | Testing models | ArabicMMLU (14,575 questions), QIMMA’s 14 checked benchmarks | 4.0 | Non-commercial licences on some |
| Instruction (SFT) | Teaching models to follow requests | Aya Arabic (Apache 2.0), CIDAR (10,000 reviewed pairs) | 3.5 | Mostly MSA and translated |
| Dialect evaluation | Testing dialect understanding | DialectalArabicMMLU (5 dialects incl. Syrian) | 3.5 | Add Lebanese, Iraqi, Gulf states |
| Diacritization | Vowelled text for TTS and reading | Tashkeela, SadeedDiac-25 | 3.0 | Almost no vowelled dialect text |
| Speech recognition | Training and testing ASR | MASC (CC BY 4.0), MGB-2, SADA, Casablanca, Bulbul | 3.0 | Open dialect speech; see dialects table |
| Documents and printed OCR | Reading PDFs and scans | KITAB-Bench, DEAM (18,275 documents) | 3.0 | Legal and government scans |
| Named entities and PII | Extraction, privacy | Wojood (21 types), OpenMed PII Arabic | 3.0 | Legal entity types |
| RAG question answering | Testing retrieval and answers | ALRAGE, SILMA RAGQA, Arabic RAG Leaderboard data | 3.0 | Domain sets with gold passages |
| Embedding and reranker training | Training retrievers | ArabicMTEB (94 datasets), Arabic mMARCO-style triplets used by GATE-Reranker | 3.0 | Domain pairs (legal, medical) |
| Dialect ID | Routing by dialect | MADAR, NADI | 3.0 | Commercial-use licences |
| Parallel translation | MT between dialects, MSA and English | MADAR (research-only) | 2.5 | Openly licensed dialect-English pairs |
| Handwriting | Reading handwritten text | Muharaf (non-commercial), Online-KHATT | 2.5 | Modern handwriting, numerals, forms |
| Receipts, invoices and forms | Extracting fields | ReceiptSense (20,000 receipts) | 2.5 | Handwritten invoices; see invoice section |
| Safety and red-team | Testing guards and refusals | AraTrust (522), SalamahBench (by request), ASAS | 2.5 | Dialect and Arabizi attacks |
| Preference (DPO, RLHF) | Aligning tone, culture, safety | [ARABPREF](https://arxiv.org/pdf/2610.25362): 31,060 training pairs on etiquette across all 22 Arab League countries, MSA and English, licence not stated | 2.5 | Preference data for helpfulness, dialect and law |
| Medical | Health agents | MedArabiQ, MedAraBench (in QIMMA) | 2.5 | Clinical dialogue, dialect |
| Text-to-speech | Training voices | ClArTTS (12 hours, one voice, Classical), Habibi benchmark | 2.0 | Multi-speaker dialect voices |
| Tool calling and agent traces | Training agents to use tools | QCRI Arabic xLAM and Glaive translations | 2.0 | Native Arabic multi-step agent traces |
| Legal | Legal agents | ALARB, ALCD, ArabLegalEval (all Saudi) | 2.0 | Every other Arab legal system, Syria first |

## Sources

All pages below were opened for this review; scores and numbers above come from them.

- Leaderboards: [QIMMA](https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard) · [HELM Arabic](https://crfm.stanford.edu/2025/12/18/helm-arabic.html) · [HELM Arabic Enterprise](https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html) · [Open Arabic LLM Leaderboard v2](https://huggingface.co/blog/leaderboard-arabic-v2) · [AraGen and Arabic IFEval](https://huggingface.co/blog/leaderboard-3c3h-aragen-ifeval) · [Arabic RAG Leaderboard](https://huggingface.co/blog/Navid-AI/arabic-rag-leaderboard) · [Open Universal Arabic ASR Leaderboard](https://arxiv.org/html/2412.13788v1)
- LLMs: [Jais 2 70B model card](https://huggingface.co/inception42/Jais-2-70B-Chat) · [Jais 2 launch coverage](https://www.khaleejtimes.com/uae/largest-arabic-ai-model-jais-2-what-it-can-do) · [Falcon-H1-Arabic](https://huggingface.co/blog/tiiuae/falcon-h1-arabic) · [Falcon-H1-Arabic rankings](https://itbrief.com.au/story/uae-s-falcon-h1-arabic-tops-open-arabic-llm-rankings) · [Karnak](https://huggingface.co/Applied-Innovation-Center/Karnak/blob/main/README.md) · [ALLaM 7B](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview) · [Fanar 2.0](https://arxiv.org/abs/2603.16397) · [SILMA Kashif](https://huggingface.co/silma-ai/SILMA-Kashif-2B-Instruct-v1.0)
- Tool calling: [Arabic Prompts with English Tools](https://arxiv.org/html/2601.05101v1) · [Tool Calling for Arabic LLMs](https://arxiv.org/html/2509.20957v1)
- Retrieval and tokenizers: [Swan and ArabicMTEB](https://arxiv.org/html/2411.01192v3) · [Qwen3 Embedding](https://qwenlm.github.io/blog/qwen3-embedding) · [BGE-M3](https://arxiv.org/abs/2402.03216v1) · [Namaa ARA-Reranker](https://huggingface.co/NAMAA-Space/Namaa-ARA-Reranker-V1) · [GATE-Reranker](https://aclanthology.org/2026.osact-1.5/) · [Elasticsearch language analyzers](https://elastic.co/guide/en/elasticsearch/reference/current/analysis-lang-analyzer.html) · [AraLLaMA vocabulary expansion](https://arxiv.org/pdf/2412.12310) · [Arabic tokenizer study](https://arxiv.org/abs/2512.18399v1)
- OCR: [KITAB-Bench](https://arxiv.org/html/2502.14949v2) · [QARI-OCR](https://arxiv.org/html/2506.02295v1) · [Baseer](https://arxiv.org/abs/2509.18174) · [Mistral OCR 4](https://mistral.ai/news/ocr-4)
- Speech: [Almieyar](https://arxiv.org/pdf/2609.35564) · [Habibi TTS](https://arxiv.org/html/2601.13802v2) · [NADI 2025](https://arxiv.org/html/2509.02038v2)
- NLP toolkits: [CAMeL Tools](https://pypi.org/project/camel-tools/) · [Farasa](https://farasa.qcri.org) · [Wojood](https://aclanthology.org/2022.lrec-1.387/) · [Sadeed](https://arxiv.org/html/2504.21635v2)
- Translation, datasets, legal, safety: [Dialectal MT with LLMs](https://arxiv.org/pdf/2611.02271) · [DialectalArabicMMLU](https://arxiv.org/pdf/2510.27543) · [AraMix](https://arxiv.org/html/2512.18834v1) · [ArabLegalEval](https://arxiv.org/html/2408.07983v1) · [ALARB](https://arxiv.org/html/2510.00694v1) · [ALCD legal cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC12860909/) · [Arabic benchmark survey](https://arxiv.org/pdf/2510.13430) · [AraTrust](https://arxiv.org/abs/2403.09017v3) · [FanarGuard](https://arxiv.org/abs/2511.18852v1)

* Dialect speech: [Almieyar per-dialect results](https://arxiv.org/pdf/2609.35564) · [Casablanca](https://arxiv.org/html/2410.04527v1) · [Bulbul](https://arxiv.org/pdf/2608.21950) · [SADA evaluation](https://arxiv.org/html/2508.12968v1) · [Azure Speech languages](https://learn.microsoft.com/azure/ai-services/speech-service/language-support?tabs=stt) · [Google Speech-to-Text languages](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages) · [Munsit launch](https://mena.entrepreneur.com/news-and-trends/cntxt-ai-launches-munsit-the-worlds-most-accurate-arabic/504008) · [ElevenLabs Arabic STT](https://elevenlabs.io/speech-to-text/arabic)
* Security and privacy: [SalamahBench](https://arxiv.org/pdf/2603.04410) · [ASAS red-team](https://arxiv.org/pdf/2608.21985) · [Arabizi jailbreak study](https://arxiv.org/html/2406.18725v2) · [OpenMed PII Arabic](https://huggingface.co/OpenMed/OpenMed-PII-Arabic-BigMed-Large-560M-v1) · [Seter discussion](https://discuss.huggingface.co/t/open-pii-models-for-arabic-english-first-filters-are-weak-on-names/191773) · [AILuminate](https://arxiv.org/html/2503.05731v1) · [Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025)
* Evaluation organisations: [Artificial Analysis Arabic](https://artificialanalysis.ai/models/multilingual/arabic) · [SEAL Arabic](https://labs.scale.com/leaderboard/arabic) · [ABBL](https://huggingface.co/blog/silma-ai/arabic-llm-leaderboard) · [Inspect](https://www.aisi.gov.uk/blog/open-sourcing-our-testing-framework-inspect) · [Project Moonshot](https://oecd.ai/en/catalogue/tools/project-moonshot)
* Singapore: [Qwen-SEA-LION v4.5](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT) · [SEA-LION paper](https://arxiv.org/html/2504.05747v4) · [Switch to Qwen](https://technode.com/2025/11/25/singapores-national-ai-program-drops-meta-model-and-switches-to-alibabas-qwen/) · [MERaLiON-AudioLLM](https://arxiv.org/html/2412.09818v1) · [MERaLiON downloads](https://www.a-star.edu.sg/i2r/research/I2RTechs/research/i2r-techs-solutions/meralion-is-available-for-download-from-hugging-face) · [SEA-HELM](https://arxiv.org/html/2502.14301v2) · [LionGuard 2](https://arxiv.org/html/2507.15339v1) · [SEACrowd](https://aclanthology.org/2024.emnlp-main.296/) · [National programme announcement](https://www.a-star.edu.sg/i2r/news-accolades/universal-tag/NewsNAccolades/press-releases/SEA-LLM) · [Masader](https://raw.githubusercontent.com/ARBML/masader/HEAD/README.md)
* Sovereign AI: [HUMAIN and ALLaM 34B](https://www.arabnews.com/node/2614195/amp) · [Saudi strategy](https://semafor.com/article/09/04/2026/the-switzerland-of-ai-saudi-arabias-big-ai-bet) · [ALLaM 34B evaluation](https://arxiv.org/abs/2508.17378v1) · [India scorecard](https://analyticsindiamag.com/ai-features/indian-llms-2026-scorecard-what-shipped-and-what-stalled) · [Korea round one](https://www.koreatimes.co.kr/amp/business/tech-science/20260115/naver-cloud-nc-ai-cut-from-national-ai-foundation-model-race) · [EstLLM](https://arxiv.org/html/2603.02041v1) · [Apertus](https://apertus-ai.org/) · [Poro](https://www.amd.com/en/blogs/2024/europes-open-language-model-poro-a-milestone-for-european-ai-and-low-resource-languages.html) · [Poro 2](https://www.amd.com/en/blogs/2025/silo-ai-continued-pretraining-provides-blueprint-for-gla.html) · [Typhoon 2](https://arxiv.org/html/2412.13702v2) · [Sahabat-AI](https://www.gotocompany.com/en/news/press/sahabat-ai-gets-smarter-indosat-and-goto-launch-new-70-billion-parameter-model-with-multilingual-chat-service) · [GPT-NL](https://www.computerweekly.com/news/366642524/Netherlands-moves-GPT-NL-from-lab-to-live-first-pilots-under-way)
* Invoice OCR: [ReceiptSense](https://arxiv.org/html/2406.04493v2) · [Invizo](https://arxiv.org/html/2502.05277v1) · [Baseer Nakba](https://huggingface.co/Misraj/Baseer__Nakba/blob/main/README.md) · [Label Studio](https://raw.githubusercontent.com/HumanSignal/label-studio/develop/README.md) · [Label Studio PDF OCR template](https://labelstud.io/templates/pdf_ocr)

- Datasets: [MASC](https://ieee-dataport.org/open-access/massive-arabic-speech-corpus-masc) · [MADAR](https://camel.abudhabi.nyu.edu/madar-parallel-corpus) · [Shami](https://aclanthology.org/L18-1576) · [CIDAR](https://huggingface.co/datasets/arbml/CIDAR/raw/main/README.md) · [Arabic Aya](https://huggingface.co/datasets/2A2I/Arabic_Aya/raw/fe6279fe9948c014f02aa105642e36d4efd372ea/README.md) · [Tashkeela](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5310197/) · [Muharaf](https://arxiv.org/html/2406.09630v2) · [MGB-2](https://arxiv.org/abs/1609.05625v3) · [ArabicMMLU](https://raw.githubusercontent.com/mbzuai-nlp/ArabicMMLU/main/README.md)
- Related languages: [Maltese as an Arabic dialect](https://aclanthology.org/2023.cawl-1.4/) · [HeArBERT](https://arxiv.org/html/2402.16065v1) · [Arabic-script OCR case study](https://arxiv.org/pdf/2402.10943) · [PsOCR](https://arxiv.org/html/2505.10055v1) · [Sorani NER](https://arxiv.org/pdf/2511.22315)

* Pipeline, RAG and voice: [Quantization in multilingual LLMs](https://arxiv.org/html/2407.03211v2) · [Qdrant 1.15](https://qdrant.tech/blog/qdrant-1.15.x/) · [PyArabic](https://joss.theoj.org/papers/10.21105/joss.04886.pdf) · [DEAM](https://aclanthology.org/2026.emnlp-main.2329/) · [VisR-Bench](https://arxiv.org/html/2508.07493v2) · [LegalGraphRAG](https://arxiv.org/html/2605.28120) · [Cohere Transcribe Arabic](https://docs.cohere.com/docs/transcribe-arabic) · [Audar ASR](https://huggingface.co/audarai/Audar-ASR-V1-Turbo) · [Typhoon ASR Real-time](https://arxiv.org/html/2601.13044v1) · [Silero VAD](https://raw.githubusercontent.com/snakers4/silero-vad/master/README.md) · [Diarization benchmark](https://arxiv.org/html/2509.26177v1) · [ClArTTS](https://huggingface.co/datasets/MBZUAI/ClArTTS/blob/main/README.md) · [ARABPREF](https://arxiv.org/pdf/2610.25362)

- Syrian sub-dialects: [Nabra](https://aclanthology.org/2023.arabicnlp-1.2/) · [Currasat](https://sina.birzeit.edu/currasat/about-en.html) · [ARCADE](https://arxiv.org/html/2601.02209) · [NADI 2021](https://ar5iv.arxiv.org/html/2103.08466) · [Syrian Arabic overview](https://en.wikipedia.org/wiki/Syrian_arabic) · [Euphrates dialect study](https://omran.dohainstitute.org/en/041/pages/art04.aspx) · [SYRA](https://huggingface.co/datasets/Overtech/syrian-arabic-speech-dataset) · [Syrian Postcast speech](https://huggingface.co/datasets/oddadmix/arabic-audio-collection-syrian-podcast) · [Arabic Speech Corpus](https://huggingface.co/datasets/halabi2016/arabic_speech_corpus) · [Lahgtna Levantine TTS](https://huggingface.co/datasets/mohammedaly22/lahgtna-levantine-tts) · [MASC Levantine partition](https://huggingface.co/datasets/otozz/levantine_train_set) · [UFAL North Levantine](https://huggingface.co/datasets/FrancophonIA/UFAL_Parallel_Corpus_of_North_Levantine_1.0) · [FineWeb2 North Levantine](https://huggingface.co/datasets/Omartificial-Intelligence-Space/FineWeb2-North-Levantine-Arabic) · [SpeechData.ai Levantine](https://huggingface.co/datasets/SpeechDataAI/levantine-arabic-conversational-speech) · [uDistil-Whisper](https://arxiv.org/html/2407.01257v5) · [Sudanese self-training](https://arxiv.org/html/2601.06802v1) · [Pooled dialect Whisper](https://arxiv.org/pdf/2506.02627)
