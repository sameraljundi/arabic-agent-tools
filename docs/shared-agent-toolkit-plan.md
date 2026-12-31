# Shared agent toolkit for your AI projects

Dec 31, 2026 · @Khalid

## Summary

Build one shared MCP tool server and let every project’s agent call it. MCP (spec version 2026-07-28) is now the common tool standard, supported by Claude, ChatGPT, the OpenAI Agents SDK and Google ADK, so one server serves all four projects and any agent framework.

- **Shared tool server:** FastMCP 3 in Python, deployed as a Docker service on Render beside your existing legal services, with OAuth on every tool.
- **Shared services behind it:** Postgres with hybrid vector and keyword search (Neon fits), Docling for document ingestion, multilingual embeddings that handle Arabic, Langfuse for tracing and evals, Render Workflows for long jobs.
- **Shared Arabic layer:** text normalisation, dialect detection and rewrite to MSA, a Syrian places gazetteer, a Syrian names list, personal-data masking and a guard model, used by all four projects.
- **Shared voice layer:** speech in and out for every agent, trained on one consented Syrian dialect speech collection that the speech project runs for all.
- **Per project:** a thin agent (Claude Agent SDK by default) with its own prompts, Agent Skills and SvelteKit front end on Vercel, plus its own content: laws, farming guidance, tourism facts or speech recordings.

The four projects are the Syrian legal AI, the Syrian farming AI, the Syria tourism guide, and Arabic speech and dialects. The sections below say which shared pieces each one uses, and list every piece of content, shared or kept per project.

## Ranked shortlist

The top six are the core of the shared toolkit; the rest are added as each need appears. Status and versions were checked on Dec 31, 2026.

| # | Tool | Layer | Why it’s on the list |
| --- | --- | --- | --- |
| 1 | [Model Context Protocol (MCP)](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | Tool standard | Version 2026-07-28 made the protocol stateless over HTTP with routable headers, so one hosted server can serve many agents. It is governed by the Agentic AI Foundation under the Linux Foundation. |
| 2 | [FastMCP 3](https://gofastmcp.com/docs/v3/updates.md) | Shared tool server | Python framework with built-in OAuth providers (Auth0, WorkOS, Google, Entra ID and more), server mounting and proxying, and OpenTelemetry tracing. |
| 3 | [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview.md) | Agent runtime | Python and TypeScript; a finished agent loop with subagents, hooks, permissions, sessions, Skills and MCP built in. Claude models only. |
| 4 | Postgres with hybrid search, such as [Neon Lakebase Search](https://neon.com/blog/lakebase-search-retrieval-agents) | Retrieval store | Vector and BM25 keyword search in one SQL query, pgvector-compatible. Legal retrieval needs both: in one Arabic statute study, adding BM25 to the dense model lifted the weakest law’s score from 0.087 to 0.207. |
| 5 | [Qwen3-Embedding and Qwen3-Reranker](https://arxiv.org/html/2506.05176v3) | Embeddings | Apache 2.0, sizes 0.6B to 8B. The 8B model scored 70.58 on multilingual MTEB and topped [Arabic statute retrieval](https://arxiv.org/pdf/2610.38336) at 0.849 MRR@10, ahead of Gemini-Embedding-2 at 0.624. |
| 6 | [Docling](https://pypi.org/project/docling/2.94.0/) | Document ingestion | MIT licence; turns PDF, Word, PowerPoint, Excel, HTML and scans into clean text, and ships its own MCP server. |
| 7 | [Langfuse](https://github.com/langfuse/langfuse) | Tracing, prompts, evals | MIT core, self-hostable with Docker; traces, prompt versions, datasets and LLM-as-judge in one place, with Vercel AI SDK and LangChain integrations. |
| 8 | [Render Workflows](https://render.com/changelog/render-workflows-now-generally-available) | Durable jobs | Generally available Dec 21, 2026 for Python and TypeScript; saves each step, can sleep up to 30 days and wait for a human signal. Fits your existing Render setup. |
| 9 | [Vercel AI SDK 7](https://vercel.com/blog/ai-sdk-7) | Front end | Streaming chat UI, tool approvals, and a durable WorkflowAgent. MCP servers can be mounted in a SvelteKit route with [mcp-handler](https://vercel.com/docs/mcp/deploy-mcp-servers-to-vercel). |
| 10 | [NeMo Guardrails](https://resources.rework.com/tools/ai-data-infra/best-ai-guardrails-tools-2026) with Prompt Guard 2 | Guardrails | Apache 2.0 rails on input, output, retrieval and tool calls; Meta’s Prompt Guard 2 adds a prompt-injection classifier. |
| 11 | [DeepEval](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i) | Test suites | Open source, runs in pytest, 50+ metrics including agent metrics. Promptfoo was bought by OpenAI in early 2026, per the same article. |
| 12 | Web search API: [Exa, Tavily, Brave or Parallel](https://www.braintrust.dev/articles/best-web-search-apis-mcps-ai-agents-2026) | Web tools | Each has an MCP server; pick by measured cost per correct answer. Brave and Exa run their own index; Tavily adds extract and crawl. |
| 13 | [Mem0](https://www.digitalapplied.com/blog/open-source-agent-memory-mem0-letta-zep-compared) | User memory | Apache 2.0 SDK for per-user facts that change. Use Graphiti (Zep) instead where you must show what was believed and when it changed. |
| 14 | [Agent Skills](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) | Packaging know-how | A folder with a SKILL.md and scripts; supported by 70+ platforms including ChatGPT, Cursor and GitHub Copilot. Good home for each domain’s procedures. |
| 15 | [A2A protocol](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) | Agent to agent | Version 1.0, 150+ organisations, [moved to the Agentic AI Foundation](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards) in Aug 2026. Add it only if one project’s agent must hand work to another’s. |

Alternatives worth knowing, per two framework comparisons ([Speakeasy](https://www.speakeasy.com/blog/ai-agent-framework-comparison), [Diagrid](https://www.diagrid.io/blog/ai-agent-frameworks)): PydanticAI if you want typed Python and any model provider; LangGraph if you need explicit graph state and checkpoints; Mastra for an all-TypeScript stack. [Claude Managed Agents](https://claude.com/blog/claude-managed-agents) (public beta, standard token rates plus $0.08 per session-hour) is the hosted option if you’d rather not run the agent loop yourself.

## Shared vs domain-specific

The code and services are shared; the data, prompts and rules stay with each project.

| Layer | Build once, shared | Kept per project |
| --- | --- | --- |
| Tools | One MCP server with generic tools: search documents, ingest a document, web search, fetch a page, remember and recall, run code in a sandbox, start and check a long job | Domain tools that only one project needs, mounted as a separate MCP server so the shared one stays clean |
| Retrieval | Ingestion pipeline (Docling), chunking, embedding model, reranker, hybrid search code | Each project’s corpus in its own schema or database, with its own metadata (for law: statute, article number, date in force) |
| Agent | A starter template: agent loop, tracing, guardrail hooks, error handling | System prompt, Agent Skills with domain procedures, which tools are allowed |
| Memory | Memory service and its API | Which facts are worth keeping for that domain’s users |
| Quality | Langfuse instance, DeepEval harness, CI job that runs tests on every change | Each project’s test questions and expected answers, written by a domain expert |
| Safety | Guardrail service, OAuth, per-tool scopes, rate limits | Domain rules, such as “cite the article for every legal claim” or what counts as advice the agent must not give |
| Hosting | Render for the tool server and workflows; Vercel for front ends | Each project’s front end and domain name |

Arabic matters in the shared layer, not only in one project. Choose the embedding model, OCR and chunking once with Arabic in mind, because that choice is hard to change after the corpora are indexed. An Arabic RAG study found sentence-aware chunking scored best, and adding a reranker raised the overall score from 70.99 to 74.15 ([arXiv 2506.06339](https://arxiv.org/pdf/2506.06339)), and on scanned Arabic documents vision-language models beat Tesseract and EasyOCR by a wide margin ([KITAB-Bench](https://arxiv.org/html/2502.14949v2)).

## Recommended architecture

Each project keeps a thin agent and calls the same MCP server, which in turn uses one set of shared services.

*Diagram: Every project's agent calls one shared tool server (shared toolkit architecture · 4 agents, 1 tool server, 5 services)*

MCP over HTTP, OAuth\
Syrian legal AI · Own prompts and Skills · SvelteKit on Vercel\
Canada-Syria access · Own prompts and Skills · Front end on Vercel\
Project 3 · Domain to confirm · Same agent template\
Project 4 · Domain to confirm · Same agent template\
Shared MCP tool server: FastMCP on Render · OAuth scopes, guardrails and Langfuse tracing on every tool call\
Search documents\
Ingest a document\
Web search\
Fetch a page\
Remember and recall\
Run code in a sandbox\
Start a long job\
Check a job\
Postgres · vector + keyword\
Docling · ingest and OCR\
Embeddings · Qwen3 + reranker\
Langfuse · traces and evals\
Workflows · durable jobs

- **Where it runs:** the tool server as a Docker web service on Render, next to syria-law-service and syrian-legal-orchestrator; long jobs (bulk ingestion, re-indexing, multi-step research) in Render Workflows; front ends stay on Vercel. Render also offers [sandboxes with outbound controls and credential brokering](https://thenewstack.io/render-vercel-ai-sandboxes/) for the run-code tool.
- **Why not Vercel for the tool server:** it works (SvelteKit routes can host [mcp-handler](https://vercel.com/docs/mcp/deploy-mcp-servers-to-vercel)), but each tool call is capped at 300 seconds by default, and your heavier Python work (Docling, embeddings) already lives in Docker on Render.
- **Auth:** OAuth on the MCP endpoint, with per-tool scopes so a project only sees the tools it needs. The 2026-07-28 spec prefers Client ID Metadata Documents over dynamic client registration.
- **Separation of data:** one database per project, or one schema each, so a search from one project can never return another project’s documents.
- **Upgrade path:** if a project later needs another project’s agent to do work for it, add A2A between agents; tools stay on MCP.

## Your four projects

I treated speech and dialects as the fourth project, because it has its own plan and data, and also as the shared voice layer the other three call. If the fourth project is something else, such as canada-syria-access, tell me and I’ll swap it in.

| Project | What it does | Content collected so far | Where it is now |
| --- | --- | --- | --- |
| Syrian legal AI | Answers questions on Syrian law, citing the article | 241 test questions (19 from real people); 32 of them need laws the database lacks | syrian-legal-ai on Vercel; syria-law-service and syrian-legal-orchestrator on Render; question file on your computer |
| Syrian farming AI | Gives farmers advice in Syrian dialect | 352 questions and answers across 23 topics, reviewed and corrected; 63 marked safety-critical | syria-agri-ai folder on your Mac |
| Syria tourism guide | Answers travellers’ questions about Syria | 5,779 questions and search phrases in 19 categories, with checked answers and sources; 783 still unsorted | syria-tourism-model folder on your Mac, not yet in Git |
| Arabic speech and dialects | Speech recognition for six Syrian dialect groups plus MSA | A plan: baseline test of Jais-ASR and Whisper, 10 to 20 speakers per dialect, one LoRA-tuned model | arabic-speech-and-dialects channel |

## What each project uses from the shared layer

All four projects run on the same core: the tool server, Arabic text handling, the review website, tests and safety. They differ in which extra tools they switch on. Core means needed from the start; later means once the core works.

| Shared piece | Legal | Farming | Tourism | Speech |
| --- | --- | --- | --- | --- |
| Tool server, OAuth, agent template | Core | Core | Core | Core |
| Hybrid search over the project’s own content | Core | Core | Core | No |
| Document ingestion and Arabic OCR | Core: gazette and court scans | Later: leaflets, pesticide labels | Later: brochures, menus | No |
| Arabic normalisation and dialect detection | Core | Core | Core | Core |
| Rewrite of dialect questions to MSA for search | Core | Core | Core | No |
| Syrian places gazetteer | Later: courts, addresses | Core: regions and rainfall zones | Core: sites and towns | Core: speaker’s home region |
| Maps and routes (OpenStreetMap) | No | Later | Core | No |
| Weather | No | Core | Later | No |
| Image diagnosis | No | Core: plant disease photos | Later: signs and menus | No |
| Speech in and out | Later | Core: voice notes | Later | Core: builds it |
| User memory | Core: case details | Core: farm, crops, region | Core: trip dates, nationality | No |
| Web search | Core: news of new laws | Later | Core: current news | No |
| Expert review website | Core: lawyers | Core: agronomists | Core: travel editors | Core: transcribers |
| Guard model and personal-data masking | Core | Core | Core | Core: names spoken in audio |
| Tracing and test runs | Core | Core | Core | Core: error rate per dialect |
| Long jobs (Render Workflows) | Core: re-index laws | Later | Core: nightly fact checks | Core: training and bulk transcription |

## Full list of contents

The code and the Arabic language assets are built once; each project’s facts, test questions, rules and reviewers stay its own. Status shows what exists today.

### Shared: tools on the one server

| Tool | What it does | Used by |
| --- | --- | --- |
| search\_documents | Hybrid keyword and vector search in one project’s content; returns passages with source and date | Legal, farming, tourism |
| ingest\_document | Turns PDFs, Word files, scans and web pages into clean text, chunks and index entries | Legal, farming, tourism |
| read\_image | Reads text from photos and answers questions about an image through a vision model | Legal, farming, tourism |
| transcribe\_audio | Arabic speech to text, with a dialect label | All four |
| speak\_text | Text to Arabic speech in a chosen voice | Farming, tourism, speech |
| detect\_dialect and to\_msa | Labels the dialect and rewrites the question in MSA or English for search | All four |
| normalise\_arabic | Unifies letter forms, diacritics and numerals; turns Arabizi into Arabic script | All four |
| extract\_entities | Finds names, places, Hijri and Gregorian dates, money, laws and crops | Legal, farming, tourism |
| mask\_pii | Finds and hides names, phone numbers and ID numbers before anything is stored | All four |
| guard\_check | Safety screen on what users send, what the agent answers and each tool call | All four |
| web\_search and fetch\_page | Current information with source links | Legal, tourism |
| places, geocode and route | OpenStreetMap places, coordinates, routes and travel times ([osm-mcp](https://raw.githubusercontent.com/ni-c/osm-mcp/HEAD/README.md), MIT; map data needs OSM attribution) | Tourism, farming |
| weather | Forecast, past weather and seasonal outlook ([open-meteo-mcp](https://github.com/cmer81/open-meteo-mcp), MIT; Open-Meteo is free for non-commercial use only) | Farming, tourism |
| remember and recall | Facts about each user that carry across conversations | Legal, farming, tourism |
| send\_for\_review | Puts an answer or a data item in the expert review queue | All four |
| start\_job and check\_job | Runs and tracks long jobs | All four |

### Shared: Arabic language assets

| Asset | What it holds | Status |
| --- | --- | --- |
| Normalisation rules | Alif and Hamza forms, Taa marbuta, diacritics, Arabic-Indic numerals, letter elongation | Exists in CAMeL Tools; wrap once |
| Syrian dialect glossary | Everyday dialect words and phrases with MSA and English meaning, tagged by region; seeded from all three question sets | To build |
| Syrian places gazetteer | Governorates, districts, towns, villages and historic sites, with Arabic, English, French and Turkish spellings and coordinates | To build from OpenStreetMap |
| Syrian names list | First names, family names and kunyas, for masking and entity tagging; English-first filters miss them | To build |
| Dates, money and units | Hijri and Gregorian dates, Syrian pound and dollar amounts, dunam and hectare | To build; small |
| Arabizi converter | Latin-script Arabic to Arabic script | To adapt |
| Dialect detection model | Six Syrian dialect groups and the main other Arabic varieties | CAMeL Tools today (64.4% recall on Syrian); retrain on your own text and speech |
| Arabic tool-calling examples | Bilingual tool calls for tuning a self-hosted model | Later; QCRI’s translated sets plus examples from each project |

### Shared: data, review and quality

| Item | What it holds | Status |
| --- | --- | --- |
| Postgres with hybrid search | One schema per project so searches never cross projects | Planned |
| Embedding model and reranker | Qwen3-Embedding and Qwen3-Reranker, tested on each project’s own questions | Planned |
| Ingestion pipeline | Docling layout, vision OCR, CAMeL normalisation, chunks by article or section | Planned |
| One question-and-answer format | Question in MSA, dialect and other languages; answer; sources; region; safety flag; reviewer; valid-until date | To define, then map your three question sets into it |
| Expert review website | Reviewers approve, fix or reject answers and data; one site with a mode per project | Farming version was being built when its run stopped |
| Labelling tool | Label Studio for text, images and audio | Planned |
| Test harness | DeepEval on every change, Inspect for red-team runs, Langfuse for traces | Planned |
| Arabic attack set | 200 or more Syrian-context, dialect and Arabizi red-team prompts | To build |
| Freshness checker | Flags any answer whose source has passed its valid-until date | To build; tourism and legal need it most |

### Shared: voice layer

| Part | Choice | Status |
| --- | --- | --- |
| Voice detection | Silero VAD | Ready to use |
| Speech recognition | [Cohere Transcribe Arabic](https://huggingface.co/blog/CohereLabs/cohere-transcribe-arabic-07-2026-release) (2B, Apache 2.0) or Whisper-large-v3 to start; swap in the Syrian fine-tune once it wins on each dialect’s test set | Baseline test planned |
| Speech output | ElevenLabs now; a Habibi fine-tune on a Syrian voice later | Later |
| Voice agent framework | Pipecat (BSD-2, Python) fits your Python stack; LiveKit Agents (Apache 2.0) if you want one vendor for phone numbers and hosting ([comparison](https://resources.rework.com/tools/ai-data-infra/livekit-vs-pipecat), Dec 2026) | To choose |
| Channels | Web microphone first, then WhatsApp or Telegram voice notes, then a phone line | Later |

### Shared: front end

- **Chat template:** SvelteKit with right-to-left layout, a sources panel, a voice button, and buttons to rate or report an answer that feed the review queue.
- **Streaming:** Vercel AI SDK 7 for streaming replies and tool approvals.

### Syrian legal AI: its own content

| Content | What it holds | Status |
| --- | --- | --- |
| Law corpus | Laws, legislative decrees, the official gazette and amendments, each article with in-force and repeal dates | In syria-law-service; 32 questions need missing laws, the largest being Civil Status Law 13 of 2021, which replaced the 2007 law the database still shows as active |
| Court rulings | Rulings, with names removed | Not collected |
| Law graph | Links between law, chapter, article, amendment and cross-reference | To build, 3 to 5 weeks |
| Legal entity schema | Law, article, decree, court, case number, dates | To define |
| Test questions | 241 questions in Arabic and English, 53 also in Syrian dialect, Turkish, Kurmanji, German and French | On your computer |
| Syrian legal benchmark | 300 to 500 checked questions and answers plus 50 multi-step agent tasks | To build with lawyers |
| Rules | Cite an article for every legal claim; where information ends and advice begins; when to refer to a lawyer | To write |
| Reviewers | Syrian lawyers | To recruit |

### Syrian farming AI: its own content

| Content | What it holds | Status |
| --- | --- | --- |
| Questions and answers | 352 across 23 topics, reviewed and corrected; 63 safety-critical | On your Mac |
| Crop calendars | Sowing, irrigation and harvest timing per crop and region, by Syria’s five rainfall stability zones | To collect |
| Pest and disease guide | Symptoms, photos, causes, and organic and chemical options per crop | To collect |
| Pesticide and fertiliser register | Products registered in Syria, active ingredient, dose, pre-harvest interval, protective equipment | To collect; safety-critical |
| Plant disease photos | [LeafNet](https://arxiv.org/pdf/2602.13662v2) to start (about 186,000 leaf images, 22 crops), plus photos of Syrian crops such as wheat, olives, pistachios and cotton | To collect |
| Water and irrigation | Wells, drip systems, schedules per crop | To collect |
| Prices | Crop and input prices by governorate, dated | To collect; changes weekly |
| Safety rules | Doses only quoted from the register, never written by the model; poisoning questions get first aid and the emergency number; unsure photo diagnoses go to an agronomist | Partly in the 63 flags |
| Must-pass test | All 63 safety-critical items pass before any farmer sees an answer | Items exist |
| Reviewers | Agronomists | Review site was being built |

General vision models are not yet reliable at naming a plant disease: in LeafNet’s tests, GPT-4o did well at telling healthy from diseased leaves but scored about 65% on naming the pathogen, and many open models were near chance. A tuned model plus an agronomist check is the safer path. Field evaluation should also cover usefulness and trust, not only accuracy ([IFPRI](https://www.cgiar.org/news-events/news/beyond-model-evaluating-ai-agricultural-advisory-systems-so-they-work-field), May 2026).

### Syria tourism guide: its own content

| Content | What it holds | Status |
| --- | --- | --- |
| Question set | 5,779 questions and phrases in 19 categories, with checked answers and sources | On your Mac; 783 unsorted |
| Places database | Sites, museums, hotels and restaurants with coordinates, hours, prices, photos and the date each was checked | To build from OpenStreetMap, then check |
| Entry and visas | Rules by nationality, border crossings and fees, each with source and date | To collect; changes often |
| Safety advisories | Government travel advisories by country, dated | To collect |
| Transport | Intercity buses, taxis, flights, routes and typical times | To collect |
| Money | Exchange, cash and cards, typical costs | To collect; changes often |
| Itineraries | Sample routes by number of days and interests | To write |
| Calendar | Public holidays, Ramadan, Eid and festivals | To collect each year |
| Rules | Every price, rule and opening hour shows the date it was checked; safety answers point to official advisories | To write |
| Failure test | Your current guide run on the question set to find where it fails | Was next when its run stopped |
| Reviewers | Travel editors or local guides | To recruit |

### Arabic speech and dialects: its own content

| Content | What it holds | Status |
| --- | --- | --- |
| Dialect groups | Damascene, Aleppine, Coastal, Central, Southern, Eastern, plus MSA | Defined |
| Recordings | Consented speech per dialect group (next section) | To collect |
| Transcription guide | One consistent spelling for dialect words, and tags for noise and code-switching | To write |
| Prompt sets | Sentences drawn from the legal, farming and tourism question sets, so the model learns their words | To build |
| Test sets | 1 to 2 hours per dialect from speakers kept out of training, plus the Syrian parts of SHAMS and Almieyar | To build |
| Baselines | Whisper, Jais-ASR, Cohere Transcribe Arabic and Voxtral on each test set | Planned |
| Consent records | One per speaker, linked to each clip | To set up |
| Models | Syrian speech recognition first, then a Syrian voice for speech output | Later |

## Collecting dialect voice data

You can collect Syrian dialect speech to train your own models, and you will need to: today’s Syrian speech data is research-only or test-only. One collection can serve all four projects if the recording prompts come from their question sets.

### What exists today

| Dataset | Syrian content | Size | Licence | Good for |
| --- | --- | --- | --- | --- |
| Bulbul | Yes | 61.5 hours, 16 dialects | Research only | Research and testing |
| Almieyar | Syrian test set | 13.7 hours, 17 dialects | Test only | Measuring your model |
| [SHAMS](https://arxiv.org/pdf/2610.01427) | 215 Syrian utterances, about 3,000 words | About 2 hours, 5 Levantine varieties | CC BY-SA for its LangMedia part | Evaluation only |
| Casablanca | None; Jordanian and Palestinian are nearest | About 48 hours, 8 dialects | YouTube links; non-commercial annotations | Research |
| Common Voice Arabic | Mostly MSA read speech | 58.1 hours in version 22 | CC0 | Training |
| MASC | Mixed sources | 1,000 hours | CC BY 4.0 | Broad pretraining |
| [LDC Levantine sets](https://catalog.ldc.upenn.edu/LDC2007S02) | Levantine telephone speech, older | Varies | Paid LDC licence | Training, if bought |
| [Arab Voices](https://arxiv.org/html/2601.13319v2) | No Syrian split; Levantine grouped | Scripts for 31 datasets, 14 dialects | Scripts only | Common splits and scoring |

On the newest open model, Cohere Transcribe Arabic, Levantine is still the hardest group in the vendor’s own tests (39.78% word error, against 16.24% for Hijazi), which is why Syrian recordings matter.

### Ways to collect

1. **Read speech:** speakers read sentences from the legal, farming and tourism questions, reworded in their own dialect. Quick to transcribe because the text is known, but less natural.
2. **Prompted free speech:** speakers answer a prompt in their own words, such as asking a friend how to get a visa or describing a sick olive tree. Natural, and needs full transcription.
3. **Role-play conversations:** two speakers of one dialect play farmer and agronomist, client and lawyer, or traveller and guide. Closest to what the agents will hear.
4. **Opt-in voice notes from users:** each voice question sent to the farming or tourism agent, with the user’s consent, becomes data. This grows as the agents are used.
5. **Licensed media:** Syrian radio, TV series and podcasts, under a written licence from the owner. Good for range of voices, weak on domain words.
6. **Partners:** Syrian universities, farmers’ cooperatives, and diaspora groups in Canada, Germany and Turkey, to reach speakers from all six groups.

### How the pipeline runs

1. A web page or a Telegram or WhatsApp bot shows a prompt, records, and asks the speaker’s dialect group, home town, age band and consent.
2. Silero VAD trims silence, and clipped or noisy clips are rejected automatically.
3. Cohere Transcribe Arabic or Whisper writes a first draft of each transcript.
4. Native speakers of that dialect correct the drafts in Label Studio, following the transcription guide; a second person checks 10%.
5. Names, phone numbers and addresses are masked in the text, and clips that reveal identity are dropped.
6. Speakers are split so nobody in a test set appears in training.
7. Whisper-large-v3, Voxtral or Cohere Transcribe Arabic is fine-tuned with LoRA and scored per dialect against the baselines.

### How much to collect

These targets are my estimate, except where a source is named.

| Stage | Per dialect group | All 7 groups |
| --- | --- | --- |
| Test set | 1 to 2 hours from at least 10 speakers kept out of training | 7 to 14 hours |
| First fine-tune | 5 hours, the adaptation split size Arab Voices uses | 35 hours |
| Usable model | 15 to 40 hours from 30 or more speakers, women and men, ages 18 to 70 | 100 to 300 hours |

The earlier plan’s 10 to 20 speakers per dialect is enough for a test set, not for training.

### Consent and licence

- **Consent:** written, per speaker, saying who uses the recordings, for what, whether they will be published, and how to withdraw.
- **Age:** adults only, unless a parent or guardian consents.
- **Licence:** chosen before recording. CC BY 4.0 would make it the first open Syrian speech set; private use keeps it yours alone.
- **Payment:** per validated hour recorded and per hour transcribed.
- **Records:** each clip ID links to its consent record.

### Effort

My estimate: 2 to 3 weeks to build the recorder and pipeline; about 4 to 6 hours of transcriber time per hour of audio when correcting machine drafts, so 400 to 600 hours for 100 hours of speech; and 2 to 3 months to a first usable Syrian model, matching the catalogue’s figure.

## Build order

Build the shared core on the legal project first, because it has real data and services today, then switch on the farming, tourism and voice pieces as their content is ready. Speech collection starts in week one, because recordings take longest. Each phase ends with a check before the next starts.

1. **Core, on legal:** stand up the FastMCP server with search\_documents and ingest\_document behind OAuth; move the law corpus into Postgres with hybrid search; test Qwen3-Embedding against BGE-M3 on 50 real legal questions; point the legal orchestrator at the server. Check: answers cite the right article on those 50 questions.
2. **Quality for all:** add Langfuse and DeepEval, define the one question-and-answer format, and load the 241 legal, 352 farming and 5,779 tourism questions into it. Check: every project has a test run on each change.
3. **Shared Arabic assets:** normalisation, dialect detection, rewrite to MSA, the places gazetteer, the names list, personal-data masking and the guard model. Check: the Arabic and Arabizi attack set passes.
4. **Expert review website:** finish the farming version as one site with modes for lawyers, agronomists, travel editors and transcribers.
5. **Farming:** weather and image tools, the pesticide register and the safety rules. Check: all 63 safety-critical items pass before any farmer sees an answer.
6. **Tourism:** places and routes, the places database, web search and the freshness checker; sort the 783 remaining entries and run the failure test. Check: every price, rule and hour shows a checked-on date.
7. **Speech, in parallel from week one:** baseline test, recorder and consent flow, then test sets first and training data after, using prompts from the three question sets.
8. **Voice for the agents:** the Pipecat voice layer with the best baseline recogniser; voice notes for farming first; swap in the Syrian model once it beats the baseline on each dialect’s test set.
9. **Later:** user memory and long jobs for every project, a tool-calling fine-tune if you self-host a model, and A2A only if one project’s agent must hand work to another’s.

The farming and tourism question sets are still on your Mac. Pushing them to GitHub, or attaching them in their channels, lets the cloud work pick them up for steps 2, 5 and 6.

## Sources

Pages opened on Dec 31, 2026. Vendor-written comparisons are marked.

1. [MCP 2026-07-28 release](https://blog.modelcontextprotocol.io/posts/2026-07-28/), MCP blog
2. [Formation of the Agentic AI Foundation](https://linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation), Linux Foundation, Dec 9, 2025
3. [A2A one-year milestones](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year), Linux Foundation, Apr 9, 2026
4. [A2A moves to the Agentic AI Foundation](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards), Axios, Aug 17, 2026
5. [Donating Agent Skills to the Agentic AI Foundation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation), Anthropic, Oct 22, 2026
6. [Claude Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview.md), Claude Code docs
7. [Claude Managed Agents](https://claude.com/blog/claude-managed-agents), Claude blog, Apr 8, 2026
8. [Choosing an agent framework in 2026](https://www.speakeasy.com/blog/ai-agent-framework-comparison), Speakeasy, Nov 9, 2026 (vendor)
9. [AI Agent Frameworks in 2026: The 17 Best Compared](https://www.diagrid.io/blog/ai-agent-frameworks), Diagrid, Oct 5, 2026 (vendor)
10. [Build an MCP server on Vercel](https://vercel.com/docs/mcp/deploy-mcp-servers-to-vercel), Vercel docs, updated Dec 16, 2026
11. [AI SDK 7](https://vercel.com/blog/ai-sdk-7), Vercel blog, Jun 25, 2026
12. [FastMCP updates](https://gofastmcp.com/docs/v3/updates.md), FastMCP docs
13. [Render Workflows now generally available](https://render.com/changelog/render-workflows-now-generally-available), Render, Dec 21, 2026
14. [Render and Vercel AI sandboxes](https://thenewstack.io/render-vercel-ai-sandboxes/), The New Stack, Nov 4, 2026
15. [Lakebase Search is generally available](https://neon.com/blog/lakebase-search-retrieval-agents), Neon, Sep 30, 2026 (vendor)
16. [Qwen3 Embedding paper](https://arxiv.org/html/2506.05176v3), arXiv
17. [Statutory article retrieval from Arabic judicial narratives](https://arxiv.org/pdf/2610.38336), arXiv, 2026
18. [Optimizing RAG pipelines for Arabic](https://arxiv.org/pdf/2506.06339), arXiv, Jun 2025
19. [KITAB-Bench: Arabic OCR and document understanding](https://arxiv.org/html/2502.14949v2), arXiv
20. [Docling on PyPI](https://pypi.org/project/docling/2.94.0/)
21. [Langfuse on GitHub](https://github.com/langfuse/langfuse)
22. [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai), GitHub
23. [Open-source agent memory: Mem0 vs Letta vs Zep](https://www.digitalapplied.com/blog/open-source-agent-memory-mem0-letta-zep-compared), Digital Applied, Aug 4, 2026
24. [Best AI guardrails tools](https://resources.rework.com/tools/ai-data-infra/best-ai-guardrails-tools-2026), Rework, Dec 10, 2026
25. [Top AI agent eval tools after Promptfoo’s exit](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i), DEV Community, Mar 2026
26. [Best web search APIs and MCPs for AI agents](https://www.braintrust.dev/articles/best-web-search-apis-mcps-ai-agents-2026), Braintrust, Sep 26, 2026 (vendor)

Added for the four-project update, pages opened on Dec 31, 2026; the dataset and speech figures without a link come from the [Arabic AI tools catalogue](https://claude.ai/artifact/XgoL8A5Y5vgxuspUbT7QcN) and its sources.

- [LeafNet plant disease dataset and benchmark](https://arxiv.org/pdf/2602.13662v2), arXiv, Feb 2026
- [Beyond the model: evaluating AI agricultural advisory systems](https://www.cgiar.org/news-events/news/beyond-model-evaluating-ai-agricultural-advisory-systems-so-they-work-field), IFPRI via CGIAR, May 18, 2026
- [open-meteo-mcp](https://github.com/cmer81/open-meteo-mcp), GitHub
- [osm-mcp](https://raw.githubusercontent.com/ni-c/osm-mcp/HEAD/README.md), GitHub
- [Meet Cohere Transcribe Arabic](https://huggingface.co/blog/CohereLabs/cohere-transcribe-arabic-07-2026-release), Hugging Face blog, Jul 7, 2026 (vendor)
- [SHAMS: Levantine Arabic speech benchmark](https://arxiv.org/pdf/2610.01427), arXiv
- [Arab Voices: mapping dialectal Arabic speech technology](https://arxiv.org/html/2601.13319v2), arXiv
- [Fisher Levantine Arabic telephone speech](https://catalog.ldc.upenn.edu/LDC2007S02), LDC catalogue
- [LiveKit vs Pipecat](https://resources.rework.com/tools/ai-data-infra/livekit-vs-pipecat), Rework, Dec 10, 2026

Your own setup was read from your Vercel and Render accounts, read only; nothing there was changed.
