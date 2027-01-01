import raw from './data/catalogue.json';

export type Lang = 'en' | 'ar';
export type Scores = {
	quality: number;
	dialects: number;
	openness: number;
	maturity: number;
	overall: number;
	dialectsLabel?: string;
};
export type Link = { label: string; url: string; kind: string; status: 'verified' | 'linked' };
export type Flag = { type: 'accuracy' | 'safety'; en: string; ar: string };
export type Quickstart = { install?: string; python: string; serve?: string; note?: string; lang?: string };
export type Entry = {
	id: string;
	name: string;
	kind: 'model' | 'tool' | 'dataset' | 'benchmark' | 'leaderboard';
	layer: string;
	builder: string;
	country: string;
	access: string;
	licence: string;
	size: string;
	hardware: string;
	summary: string;
	summaryAr: string;
	facts: string;
	scores: Scores | null;
	useCases: string[];
	dialects: string[];
	cost: string;
	costNote?: string;
	value?: boolean;
	flags: Flag[];
	reuse: string[];
	source: string;
	links: Link[];
	quickstart?: Quickstart;
	tryNote?: string;
	dtype?: string;
	independent?: string;
	region?: string;
	variants?: string[];
};
export type UseCase = {
	id: string;
	en: string;
	ar: string;
	readiness: number | null;
	layers: string[];
	best: string[];
	weakEn: string;
	weakAr: string;
};
export type Gap = {
	id: string;
	titleEn: string;
	titleAr: string;
	size: string;
	effortEn: string;
	effortAr: string;
	weeks: number | null;
	layer: string;
	best: string;
	whyEn: string;
	whyAr: string;
	buildEn: string;
	buildAr: string;
	dataEn: string;
	dataAr: string;
	firstEn: string;
	firstAr: string;
	skills: string[];
	related: string[];
	starter: boolean;
	guide?: string;
};

export const data = raw as unknown as {
	meta: { updated: string; sourceDoc: string; version: number };
	entries: Entry[];
	useCases: UseCase[];
	gaps: Gap[];
	dialects: { en: string; ar: string; family: string; best: number | null; bestSystem: string; whisper: number | null; data: string }[];
	safety: { model: string; evidence: string; privacy: string; safety: number; priv: number; overall: number; src: string }[];
	evaluators: { name: string; op: string; ind: string; what: string; facts: string; s: number[]; overall: number; url: string }[];
	countries: { en: string; ar: string; arab: boolean; prog: string; what: string; s: number[]; overall: number; url: string }[];
	smallCountries: { en: string; ar: string; built: string; how: string; cost: string; s: number[]; overall: number; url: string; try?: string }[];
	singapore: { layer: string; sg: string; facts: string; sgScore: number; arab: string; ahead: string; url: string }[];
	relatedLanguages: Record<string, { en: string; ar: string; why: string; linkEn: string; linkAr: string; carries: string; evidence: string; url: string }>;
	relatedAdvice: { en: string; ar: string };
	dataPriorities: { en: string; ar: string };
	pipelineLayers: { layer: string; en: string; ar: string; what: string; best: string; score: number; missing: string; build: string; src: string }[];
	ragFlavours: { en: string; ar: string; what: string; evidence: string; score: number; advice: string; src: string; tools: string[] }[];
	speechApproaches: { en: string; ar: string; how: string; evidence: string; limits: string; score: number; src: string }[];
	voicePipeline: { en: string; ar: string; best: string; evidence: string; score: number; advice: string; src: string }[];
	syrianSubDialects: { en: string; ar: string; where_en: string; where_ar: string; text_en: string; text_ar: string; speech_en: string; speech_ar: string; score: number; sources: string[] }[];
	syrianDatasets: { name: string; type_en: string; type_ar: string; size: string; licence: string; note_en: string; note_ar: string; url: string }[];
	syrianCollectionPlan: { summary_en: string; summary_ar: string; effort_en: string; effort_ar: string; steps: { title_en: string; title_ar: string; en: string; ar: string }[]; sources: string[] };
	dialectReadiness: { en: string; ar: string; family: string; text: string; speech: string; wer: string; cloud: string; score: number }[];
	dataTypes: { en: string; ar: string; use: string; examples: string; score: number; gap: string }[];
};

export const entries = data.entries;
export const byId = new Map(entries.map((e) => [e.id, e]));

export const LAYERS: Record<string, { en: string; ar: string }> = {
	data: { en: 'Datasets and benchmarks', ar: 'البيانات والمعايير' },
	datapipe: { en: 'Data pipelines and labelling', ar: 'مسارات البيانات والوسم' },
	ocr: { en: 'OCR and documents', ar: 'قراءة النصوص والمستندات' },
	speech: { en: 'Speech-to-text', ar: 'تحويل الكلام إلى نص' },
	tts: { en: 'Text-to-speech', ar: 'تحويل النص إلى كلام' },
	tokenizer: { en: 'Tokenizers', ar: 'المُرمِّزات' },
	nlp: { en: 'NLP toolkits', ar: 'أدوات معالجة اللغة' },
	mt: { en: 'Translation', ar: 'الترجمة' },
	embedding: { en: 'Embeddings, search and RAG', ar: 'التضمين والبحث والاسترجاع' },
	storage: { en: 'Storage and vector databases', ar: 'التخزين وقواعد المتجهات' },
	llm: { en: 'Language models', ar: 'النماذج اللغوية' },
	agent: { en: 'Agent frameworks and orchestration', ar: 'أطر الوكلاء والتنسيق' },
	safety: { en: 'Safety and privacy', ar: 'السلامة والخصوصية' },
	security: { en: 'Security', ar: 'الأمن' },
	eval: { en: 'Evaluation and monitoring', ar: 'التقييم والمراقبة' },
	serving: { en: 'Serving and performance', ar: 'التشغيل والأداء' },
	devops: { en: 'Deployment and DevOps', ar: 'النشر وDevOps' }
};

/** Order of the agent pipeline, from raw data to production. */
export const PIPELINE: { id: string; layers: string[]; en: string; ar: string }[] = [
	{ id: 'data', layers: ['data', 'datapipe'], en: 'Data', ar: 'البيانات' },
	{ id: 'ingest', layers: ['ocr', 'speech'], en: 'Ingest: documents and voice', ar: 'الإدخال: المستندات والصوت' },
	{ id: 'language', layers: ['tokenizer', 'nlp', 'mt'], en: 'Language processing', ar: 'معالجة اللغة' },
	{ id: 'retrieval', layers: ['embedding', 'storage'], en: 'Retrieval and storage', ar: 'الاسترجاع والتخزين' },
	{ id: 'reasoning', layers: ['llm', 'agent'], en: 'Reasoning and agents', ar: 'الاستدلال والوكلاء' },
	{ id: 'output', layers: ['tts'], en: 'Voice output', ar: 'الإخراج الصوتي' },
	{ id: 'trust', layers: ['safety', 'security'], en: 'Safety, privacy and security', ar: 'السلامة والخصوصية والأمن' },
	{ id: 'quality', layers: ['eval'], en: 'Evaluation and monitoring', ar: 'التقييم والمراقبة' },
	{ id: 'production', layers: ['serving', 'devops'], en: 'Serving, deployment and DevOps', ar: 'التشغيل والنشر وDevOps' }
];

/** Labels for variant tags (flavours of RAG, speech, dialect work and datasets). Unknown tags show as written. */
export const VARIANTS: Record<string, { en: string; ar: string }> = {
	'rag-hybrid': { en: 'Hybrid RAG (keyword + vector)', ar: 'استرجاع هجين (كلمات + متجهات)' },
	'rag-graph': { en: 'Graph RAG', ar: 'استرجاع بالرسم البياني' },
	'rag-agentic': { en: 'Agentic RAG', ar: 'استرجاع وكيلي' },
	'rag-multimodal': { en: 'Multimodal RAG', ar: 'استرجاع متعدد الوسائط' },
	rerank: { en: 'Reranking', ar: 'إعادة الترتيب' },
	'asr-streaming': { en: 'Streaming / real-time', ar: 'فوري / مباشر' },
	'asr-longform': { en: 'Long-form audio', ar: 'صوت طويل' },
	'asr-dialect': { en: 'Dialect-tuned', ar: 'مضبوط للهجة' },
	'tts-cloning': { en: 'Voice cloning', ar: 'استنساخ الصوت' },
	handwriting: { en: 'Handwriting', ar: 'خط اليد' },
	'doc-layout': { en: 'Layout and tables', ar: 'التخطيط والجداول' },
	pretraining: { en: 'Pretraining corpus', ar: 'مدونة تدريب مسبق' },
	instruction: { en: 'Instruction data', ar: 'بيانات تعليمات' },
	'parallel-dialect': { en: 'Parallel dialect text', ar: 'نصوص لهجية متوازية' },
	'speech-data': { en: 'Speech data', ar: 'بيانات كلام' },
	'tool-calling': { en: 'Tool calling', ar: 'استدعاء الأدوات' }
};

export const KINDS: Record<string, { en: string; ar: string }> = {
	model: { en: 'Model', ar: 'نموذج' },
	tool: { en: 'Tool', ar: 'أداة' },
	dataset: { en: 'Dataset', ar: 'بيانات' },
	benchmark: { en: 'Benchmark', ar: 'معيار' },
	leaderboard: { en: 'Leaderboard', ar: 'لوحة صدارة' }
};

export const ACCESS: Record<string, { en: string; ar: string; open: boolean }> = {
	'open-weights': { en: 'Open weights', ar: 'أوزان مفتوحة', open: true },
	'open-source': { en: 'Open source', ar: 'مفتوح المصدر', open: true },
	api: { en: 'Paid API', ar: 'واجهة مدفوعة', open: false },
	'research-only': { en: 'Research only', ar: 'للبحث فقط', open: false },
	'non-commercial': { en: 'Non-commercial', ar: 'غير تجاري', open: false },
	unknown: { en: 'Licence unclear', ar: 'الترخيص غير واضح', open: false }
};

export const COST: Record<string, { en: string; ar: string; rank: number }> = {
	free: { en: 'Free, runs on CPU', ar: 'مجاني، يعمل على المعالج', rank: 0 },
	'selfhost-small': { en: 'Free, one GPU', ar: 'مجاني، معالج رسوميات واحد', rank: 1 },
	'selfhost-big': { en: 'Free, large GPU server', ar: 'مجاني، خادم رسوميات كبير', rank: 2 },
	api: { en: 'Pay per use', ar: 'الدفع حسب الاستخدام', rank: 3 },
	unknown: { en: 'Cost unclear', ar: 'التكلفة غير واضحة', rank: 4 }
};

export const DIALECT_FAMILIES: Record<string, { en: string; ar: string }> = {
	msa: { en: 'Modern Standard', ar: 'الفصحى' },
	levantine: { en: 'Levantine', ar: 'الشامية' },
	syrian: { en: 'Syrian', ar: 'السورية' },
	gulf: { en: 'Gulf', ar: 'الخليجية' },
	egyptian: { en: 'Egyptian', ar: 'المصرية' },
	maghrebi: { en: 'Maghrebi', ar: 'المغاربية' },
	iraqi: { en: 'Iraqi', ar: 'العراقية' },
	sudanese: { en: 'Sudanese', ar: 'السودانية' },
	arabizi: { en: 'Arabizi', ar: 'العربيزي' },
	print: { en: 'Printed text', ar: 'نص مطبوع' },
	handwriting: { en: 'Handwriting', ar: 'خط اليد' },
	diacritics: { en: 'Diacritics', ar: 'التشكيل' },
	multi: { en: '200+ languages', ar: 'أكثر من 200 لغة' },
	other: { en: 'Not Arabic (reference design)', ar: 'ليس عربياً (نموذج يُحتذى)' }
};

export type Tier = 'ready' | 'usable' | 'needs' | 'none';
export function tier(score: number | null | undefined): Tier {
	if (score == null) return 'none';
	if (score >= 4) return 'ready';
	if (score >= 3) return 'usable';
	return 'needs';
}
export const TIER_LABEL: Record<Tier, { en: string; ar: string }> = {
	ready: { en: 'Ready for agents', ar: 'جاهز للوكلاء' },
	usable: { en: 'Usable with work', ar: 'قابل للاستخدام مع جهد' },
	needs: { en: 'Needs development', ar: 'يحتاج تطويراً' },
	none: { en: 'Not scored', ar: 'غير مُقيَّم' }
};

export function isOpen(e: Entry) {
	return ACCESS[e.access]?.open ?? false;
}

/** Good value: open, cheap to run and at least usable. */
export function isValue(e: Entry) {
	if (e.value) return true;
	const s = e.scores?.overall ?? 0;
	return isOpen(e) && (e.cost === 'free' || e.cost === 'selfhost-small') && s >= 3.5;
}

export function hasTry(e: Entry) {
	return !!e.quickstart || e.links.some((l) => l.kind === 'demo' || l.kind === 'colab' || l.kind === 'api');
}

export function overall(e: Entry) {
	return e.scores?.overall ?? null;
}

export function fmt(n: number | null | undefined, lang: Lang = 'en') {
	if (n == null) return '–';
	const s = Number.isInteger(n) ? n.toFixed(1) : String(n);
	return lang === 'ar' ? s.replace('.', '٫') : s;
}

function norm(s: string) {
	return s
		.toLowerCase()
		.normalize('NFKD')
		.replace(/[\u064B-\u065F\u0670]/g, '')
		.replace(/[أإآ]/g, 'ا')
		.replace(/ة/g, 'ه')
		.replace(/ى/g, 'ي');
}

const index = entries.map((e) => ({
	e,
	name: norm(e.name),
	text: norm(
		[
			e.name,
			e.builder,
			e.country,
			e.summary,
			e.summaryAr,
			e.facts,
			e.licence,
			LAYERS[e.layer]?.en,
			LAYERS[e.layer]?.ar,
			KINDS[e.kind]?.en,
			...e.useCases.map((u) => data.useCases.find((x) => x.id === u)?.en ?? ''),
			...e.dialects.map((d) => DIALECT_FAMILIES[d]?.en ?? d),
			...(e.variants ?? []).map((v) => VARIANTS[v]?.en ?? v)
		].join(' ')
	)
}));

export function search(q: string, limit = 50): Entry[] {
	const terms = norm(q).split(/\s+/).filter(Boolean);
	if (!terms.length) return [];
	const scored: { e: Entry; s: number }[] = [];
	for (const r of index) {
		let s = 0;
		let ok = true;
		for (const t of terms) {
			if (r.name.includes(t)) s += r.name.startsWith(t) ? 6 : 4;
			else if (r.text.includes(t)) s += 1;
			else {
				ok = false;
				break;
			}
		}
		if (ok) scored.push({ e: r.e, s: s + (r.e.scores?.overall ?? 0) / 10 });
	}
	return scored.sort((a, b) => b.s - a.s).slice(0, limit).map((x) => x.e);
}

export const stats = {
	entries: entries.length,
	models: entries.filter((e) => e.kind === 'model').length,
	datasets: entries.filter((e) => e.kind === 'dataset').length,
	benchmarks: entries.filter((e) => e.kind === 'benchmark' || e.kind === 'leaderboard').length,
	tools: entries.filter((e) => e.kind === 'tool').length,
	gaps: data.gaps.length,
	tryable: entries.filter(hasTry).length,
	dialects: data.dialects.length
};
