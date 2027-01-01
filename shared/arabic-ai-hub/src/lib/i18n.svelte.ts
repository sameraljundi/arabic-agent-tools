import type { Lang } from './data';

const S = {
	brand: ['Arabic AI Hub', 'منصة الذكاء الاصطناعي العربي'],
	brandSub: ['Models, data and gaps for Arabic builders', 'نماذج وبيانات وفجوات لبناة الذكاء الاصطناعي العربي'],
	navExplore: ['Explore', 'استكشف'],
	navPipeline: ['Pipeline', 'المسار'],
	pipeTitle: ['The full agent pipeline, stage by stage', 'مسار الوكيل كاملاً، مرحلة بمرحلة'],
	pipeLead: [
		'An Arabic agent needs far more than a model: data, ingestion, retrieval, storage, safety, security, evaluation, serving and deployment. Each stage shows the best Arabic-ready tools and what is still missing.',
		'يحتاج الوكيل العربي إلى أكثر بكثير من نموذج: البيانات والإدخال والاسترجاع والتخزين والسلامة والأمن والتقييم والتشغيل والنشر. تعرض كل مرحلة أفضل الأدوات الجاهزة للعربية وما زال ناقصاً.'
	],
	stageBest: ['Best score in this stage', 'أعلى درجة في هذه المرحلة'],
	notCatalogued: ['Not catalogued yet. Tools for this stage are being added.', 'لم تُفهرس بعد. تُضاف أدوات هذه المرحلة حالياً.'],
	openGaps: ['open projects', 'مشاريع مفتوحة'],
	variant: ['Flavour', 'النوع الفرعي'],
	arabicScore: ['Arabic score', 'درجة العربية'],
	pipeMissing: ['Missing for Arabic', 'ما ينقص العربية'],
	pipeBuild: ['How to build it', 'كيف يُبنى'],
	pipeBest: ['Best tools for Arabic', 'أفضل الأدوات للعربية'],
	pipeWeakest: ['Weakest layers for an Arabic agent today: security (2.0), monitoring (2.5), guardrails and voice (2.75). Strongest: text cleaning (4.0).', 'أضعف الطبقات للوكيل العربي اليوم: الأمن (2.0) والمراقبة (2.5) والحواجز الوقائية والصوت (2.75). وأقواها: تنظيف النص (4.0).'],
	ragTitle: ['RAG flavours', 'أنواع الاسترجاع المعزَّز (RAG)'],
	ragLead: ['Plain text RAG over Modern Standard Arabic works well today; visual, graph and agentic flavours fall behind because each depends on a weaker layer.', 'الاسترجاع النصي بالفصحى يعمل جيداً اليوم؛ أما الأنواع البصرية والمعرفية والوكيلية فمتأخرة لأن كلاً منها يعتمد على طبقة أضعف.'],
	advice: ['Build advice', 'نصيحة البناء'],
	evidence: ['Arabic evidence', 'الأدلة العربية'],
	dialectOneTitle: ['Dialects one by one', 'اللهجات واحدة واحدة'],
	dialectOneLead: ['Saudi is best served after MSA; Kuwaiti, Bahraini and Ahwazi have almost nothing. Syrian has good text coverage but weak, research-only speech data. Readiness is the catalogue author\'s rating from the data and error rates.', 'السعودية الأفضل خدمة بعد الفصحى؛ والكويتية والبحرينية والأهوازية بلا شيء تقريباً. للسورية تغطية نصية جيدة لكن بيانات كلامها ضعيفة وبحثية فقط. الجاهزية تقدير مؤلف الفهرس من البيانات ونسب الخطأ.'],
	textData: ['Text data', 'بيانات نصية'],
	speechData: ['Speech data', 'بيانات كلام'],
	bestWer: ['Best speech WER', 'أفضل نسبة خطأ'],
	cloudLocale: ['Cloud ASR', 'خدمة سحابية'],
	voiceTitle: ['The voice pipeline', 'مسار الصوت'],
	voiceLead: ['Voice detection works in any language, but speaker separation has no Arabic test and dialect voice data is thin.', 'كشف الصوت يعمل بأي لغة، لكن فصل المتحدثين بلا اختبار عربي وبيانات الأصوات اللهجية شحيحة.'],
	approachTitle: ['Speech recognition approaches', 'مقاربات التعرف على الكلام'],
	approachLead: ['Audio language models and large encoder-decoders now lead; Cohere Transcribe 2 (20.00% average WER) and Audar ASR top the Open Universal Arabic ASR Leaderboard.', 'النماذج الصوتية اللغوية والمرمّزات الكبيرة في الصدارة الآن؛ Cohere Transcribe 2 (‏20.00٪) وAudar ASR يتصدران لوحة Open Universal Arabic ASR.'],
	dataTypesTitle: ['Data types an agent needs', 'أنواع البيانات التي يحتاجها الوكيل'],
	dataTypesLead: ['Plenty of pretraining text and exam-style tests; thin on preference, tool-calling, dialect voice, legal and form data. Availability is the catalogue author\'s rating.', 'نصوص تدريب واختبارات وافرة؛ وشح في بيانات التفضيل واستدعاء الأدوات والأصوات اللهجية والقانون والنماذج. الإتاحة تقدير مؤلف الفهرس.'],
	availability: ['Availability', 'الإتاحة'],
	navChoose: ['Choose for me', 'اختر لي'],
	navUseCases: ['Use cases', 'حالات الاستخدام'],
	navGaps: ["What's missing", 'ما ينقص'],
	navDatasets: ['Datasets', 'البيانات'],
	navDialects: ['Dialects', 'اللهجات'],
	navEval: ['Evaluation', 'التقييم'],
	navSovereign: ['Sovereign AI', 'الذكاء الاصطناعي السيادي'],
	navCompare: ['Compare', 'قارن'],
	navContribute: ['Contribute', 'ساهم'],
	navAbout: ['Method', 'المنهجية'],
	langSwitch: ['العربية', 'English'],
	searchPh: ['Search models, datasets, tools…  e.g. Syrian speech, OCR, Apache 2.0', 'ابحث عن نماذج وبيانات وأدوات… مثل: كلام سوري، قراءة نصوص'],
	searchShort: ['Search', 'بحث'],
	heroTitle: ['Find, test and improve Arabic AI', 'اعثر على الذكاء الاصطناعي العربي وجرّبه وطوّره'],
	heroLead: [
		'Every Arabic model, dataset and benchmark we could verify, scored on one rubric, with code to try each one and a list of what the community still needs to build.',
		'كل نموذج ومجموعة بيانات ومعيار عربي أمكن التحقق منه، مُقيَّم بمقياس واحد، مع كود لتجربة كل منها وقائمة بما يحتاج المجتمع إلى بنائه.'
	],
	statEntries: ['entries', 'مُدخلاً'],
	statTry: ['ready to try', 'جاهزاً للتجربة'],
	statGaps: ['open projects', 'مشروعاً مفتوحاً'],
	statDialects: ['dialects measured', 'لهجة مُقاسة'],
	homeUseCases: ['Start from what you want to build', 'ابدأ مما تريد بناءه'],
	homeUseCasesLead: ['Readiness is the score of the weakest layer the use case needs.', 'الجاهزية هي درجة أضعف طبقة تحتاجها حالة الاستخدام.'],
	homeValue: ['Good value picks', 'خيارات ذات قيمة جيدة'],
	homeValueLead: ['Open, cheap to run and usable today.', 'مفتوحة ورخيصة التشغيل وقابلة للاستخدام اليوم.'],
	homeGaps: ['Pick a gap and start building', 'اختر فجوة وابدأ البناء'],
	homeGapsLead: [
		'Every contribution counts the same: a sovereign model, a small dialect OCR or a 10-hour speech set.',
		'كل مساهمة لها القيمة نفسها: نموذج سيادي، أو قارئ نصوص صغير للهجة، أو مجموعة كلام من 10 ساعات.'
	],
	homeFindings: ['What the catalogue found', 'ما وجده الفهرس'],
	seeAll: ['See all', 'عرض الكل'],
	readiness: ['Readiness', 'الجاهزية'],
	weakest: ['Weakest link', 'الحلقة الأضعف'],
	bestTools: ['Best tools today', 'أفضل الأدوات اليوم'],
	overall: ['Overall', 'الإجمالي'],
	quality: ['Arabic quality', 'جودة العربية'],
	dialects: ['Dialect coverage', 'تغطية اللهجات'],
	coverage: ['Coverage', 'التغطية'],
	openness: ['Openness', 'الانفتاح'],
	maturity: ['Maturity', 'النضج'],
	layer: ['Layer', 'الطبقة'],
	kind: ['Type', 'النوع'],
	useCase: ['Use case', 'حالة الاستخدام'],
	dialect: ['Dialect or script', 'اللهجة أو الخط'],
	access: ['Access', 'الإتاحة'],
	cost: ['Cost to run', 'تكلفة التشغيل'],
	minScore: ['Minimum score', 'أدنى درجة'],
	any: ['Any', 'الكل'],
	openOnly: ['Open only', 'المفتوح فقط'],
	tryOnly: ['Can try now', 'قابل للتجربة الآن'],
	hideFlagged: ['Hide accuracy warnings', 'إخفاء تحذيرات الدقة'],
	sort: ['Sort', 'الترتيب'],
	sortScore: ['Highest score', 'الأعلى درجة'],
	sortName: ['Name', 'الاسم'],
	sortCost: ['Cheapest to run', 'الأرخص تشغيلاً'],
	results: ['results', 'نتيجة'],
	clear: ['Clear filters', 'مسح المرشحات'],
	addCompare: ['Compare', 'قارن'],
	inCompare: ['In compare', 'في المقارنة'],
	tryIt: ['Try it', 'جرّبه'],
	quickstart: ['Quickstart', 'البدء السريع'],
	install: ['Install', 'التثبيت'],
	serve: ['Serve as an API', 'شغّله كواجهة برمجية'],
	notebook: ['Notebook', 'دفتر Jupyter'],
	copy: ['Copy', 'نسخ'],
	copied: ['Copied', 'تم النسخ'],
	copyNotebook: ['Copy notebook (.ipynb)', 'نسخ الدفتر (.ipynb)'],
	downloadNotebook: ['Download notebook', 'تنزيل الدفتر'],
	notebookNote: [
		'Generated from the quickstart above. Paste into a new file named model.ipynb, then open it in Colab (File > Upload notebook) or Jupyter.',
		'مُولَّد من البدء السريع أعلاه. الصقه في ملف باسم model.ipynb ثم افتحه في Colab (ملف > رفع دفتر) أو Jupyter.'
	],
	links: ['Official pages and demos', 'الصفحات الرسمية والعروض'],
	verified: ['Opened and checked', 'فُتح وتم التحقق'],
	linked: ['Linked from the official page', 'مرتبط من الصفحة الرسمية'],
	facts: ['Key facts', 'حقائق أساسية'],
	factsEnNote: ['Technical details are in English for now.', 'التفاصيل التقنية بالإنجليزية حالياً.'],
	scores: ['Scores', 'الدرجات'],
	source: ['Main source', 'المصدر الرئيسي'],
	builder: ['Builder', 'الجهة المطوِّرة'],
	country: ['Country', 'البلد'],
	licence: ['Licence', 'الترخيص'],
	size: ['Size', 'الحجم'],
	usedFor: ['Good for', 'مناسب لـ'],
	covers: ['Covers', 'يغطي'],
	reuse: ['Can help related languages', 'يمكن أن يخدم لغات قريبة'],
	reuseNote: ['Our suggestion based on shared script or language family, not a measured result.', 'اقتراحنا بناءً على الخط أو العائلة اللغوية المشتركة، وليس نتيجة مُقاسة.'],
	warnAccuracy: ['Accuracy warning', 'تحذير دقة'],
	warnSafety: ['Safety warning', 'تحذير سلامة'],
	valuePick: ['Good value', 'قيمة جيدة'],
	relatedGaps: ['Open projects that need this', 'مشاريع مفتوحة تحتاج هذا'],
	noTry: ['No hosted demo or open weights found. Read the source and contact the builder.', 'لم نجد عرضاً مستضافاً أو أوزاناً مفتوحة. راجع المصدر وتواصل مع الجهة المطوِّرة.'],
	compareTitle: ['Compare side by side', 'قارن جنباً إلى جنب'],
	compareEmpty: ['Add up to four entries with the Compare button on any card.', 'أضف حتى أربعة مُدخلات بزر «قارن» في أي بطاقة.'],
	remove: ['Remove', 'إزالة'],
	chooseTitle: ['Find the right tools for your project', 'اعثر على الأدوات المناسبة لمشروعك'],
	chooseLead: ['Answer four questions. The picks update as you go and explain why.', 'أجب عن أربعة أسئلة. تتحدث الاقتراحات أثناء إجابتك مع ذكر السبب.'],
	q1: ['What are you building?', 'ماذا تبني؟'],
	q2: ['Must data stay on your own servers?', 'هل يجب أن تبقى البيانات على خوادمك؟'],
	q3: ['Budget', 'الميزانية'],
	q4: ['Which dialect matters most?', 'أي لهجة هي الأهم؟'],
	yesSelf: ['Yes, self-host only', 'نعم، استضافة ذاتية فقط'],
	noCloud: ['No, cloud APIs are fine', 'لا، الواجهات السحابية مقبولة'],
	freeOnly: ['Free to run only', 'تشغيل مجاني فقط'],
	canPay: ['Can pay per use', 'يمكن الدفع حسب الاستخدام'],
	anyDialect: ['Any or MSA', 'أي لهجة أو الفصحى'],
	yourPicks: ['Your picks', 'اقتراحاتك'],
	noPick: ['Nothing fits all your answers in this layer yet. That is a gap worth building.', 'لا شيء يناسب كل إجاباتك في هذه الطبقة بعد. هذه فجوة تستحق البناء.'],
	why: ['Why', 'السبب'],
	gapsTitle: ["What's missing in Arabic AI", 'ما ينقص الذكاء الاصطناعي العربي'],
	gapsLead: [
		'Each gap is a project you can pick up. Small or large, every one moves Arabic AI forward, and many help Persian, Urdu, Kurdish, Hebrew and Maltese too.',
		'كل فجوة مشروع يمكنك تبنيه. صغيراً كان أم كبيراً، كل مشروع يدفع الذكاء الاصطناعي العربي إلى الأمام، وكثير منها يخدم الفارسية والأردية والكردية والعبرية والمالطية أيضاً.'
	],
	gapWhy: ['Why it matters', 'لماذا يهم'],
	gapBuild: ['How to build it', 'كيف يُبنى'],
	gapData: ['Data needed', 'البيانات المطلوبة'],
	gapEffort: ['Rough effort', 'الجهد التقريبي'],
	gapFirst: ['Good first step', 'خطوة أولى جيدة'],
	gapBestToday: ['Best option today', 'أفضل خيار اليوم'],
	gapStarter: ['Good first project', 'مشروع أول مناسب'],
	join: ['I want to help', 'أريد المساعدة'],
	propose: ['Propose a missing tool or dataset', 'اقترح أداة أو بيانات ناقصة'],
	mockTitle: ['Volunteer sign-up opens when the site goes live', 'التسجيل للتطوع يُفتح عند إطلاق الموقع'],
	mockBody: [
		'This is a preview. Nothing you type here is saved or sent. When the site launches, this will connect to the project board so you can join a team or start one.',
		'هذه نسخة تجريبية. لا يُحفظ أو يُرسل أي شيء تكتبه هنا. عند إطلاق الموقع سيرتبط هذا بلوحة المشاريع لتنضم إلى فريق أو تبدأ واحداً.'
	],
	close: ['Close', 'إغلاق'],
	skillsLabel: ['Skills', 'المهارات'],
	skill_ml: ['ML engineering', 'هندسة تعلم الآلة'],
	skill_data: ['Data collection', 'جمع البيانات'],
	skill_legal: ['Legal expertise', 'خبرة قانونية'],
	skill_code: ['Software', 'برمجيات'],
	skill_community: ['Community and native speakers', 'المجتمع والمتحدثون الأصليون'],
	skill_safety: ['Safety testing', 'اختبار السلامة'],
	datasetsTitle: ['Arabic and dialect datasets', 'بيانات العربية واللهجات'],
	datasetsLead: [
		'Modern Standard Arabic text is plentiful and mostly open. Dialect data is small and usually research-only, which blocks commercial products. Coverage scores dialect breadth; Openness scores commercial use.',
		'نصوص الفصحى وفيرة ومفتوحة غالباً. أما بيانات اللهجات فصغيرة وغالباً للبحث فقط، ما يعيق المنتجات التجارية. التغطية تقيس اتساع اللهجات، والانفتاح يقيس الاستخدام التجاري.'
	],
	commercialOk: ['Commercial use allowed', 'الاستخدام التجاري مسموح'],
	dtype: ['Data type', 'نوع البيانات'],
	dialectsTitle: ['Speech recognition by dialect', 'التعرف على الكلام حسب اللهجة'],
	dialectsLead: [
		'Share of words transcribed wrongly (WER), lower is better, zero-shot. No system handles every dialect well.',
		'نسبة الكلمات المكتوبة خطأً (WER)، الأقل أفضل، دون ضبط. لا يوجد نظام يتقن كل اللهجات.'
	],
	bestSystem: ['Best system', 'أفضل نظام'],
	whisperCol: ['Whisper-large-v3', 'Whisper-large-v3'],
	trainData: ['Public data to train or test on', 'بيانات عامة للتدريب أو الاختبار'],
	family: ['Family', 'العائلة'],
	evalTitle: ['Who evaluates Arabic AI, and how safe it is', 'من يقيّم الذكاء الاصطناعي العربي، وما مدى أمانه'],
	evalLead: [
		'Most Arabic leaderboards are run by companies that also build Arabic models. Treat their rankings as useful but not neutral.',
		'معظم لوحات الصدارة العربية تديرها شركات تبني نماذج عربية أيضاً. تعامل مع ترتيبها على أنه مفيد لكنه غير محايد.'
	],
	independent: ['Independent?', 'مستقل؟'],
	safetyTitle: ['Security and privacy', 'الأمان والخصوصية'],
	safetyLead: [
		'Most models gave unsafe answers to about half of harmful Arabic red-team prompts, and Arabizi cuts refusals sharply. For privacy, what matters is where the model runs.',
		'أعطت معظم النماذج إجابات غير آمنة لنحو نصف الطلبات العربية الضارة، والعربيزي يقلل الرفض بشدة. أما الخصوصية فتعتمد على مكان تشغيل النموذج.'
	],
	safetyCol: ['Safety', 'السلامة'],
	privacyCol: ['Privacy', 'الخصوصية'],
	sovTitle: ['Sovereign AI: who built what, and how', 'الذكاء الاصطناعي السيادي: من بنى ماذا وكيف'],
	sovLead: [
		'Four Arab states run national Arabic AI programmes. Singapore and smaller countries without frontier labs show a cheaper recipe: adapt an open model, publish everything, fund evaluation, and make government the first user.',
		'أربع دول عربية تدير برامج وطنية للذكاء الاصطناعي العربي. وتُظهر سنغافورة ودول أصغر بلا مختبرات رائدة وصفة أرخص: تكييف نموذج مفتوح، ونشر كل شيء، وتمويل التقييم، وجعل الحكومة أول مستخدم.'
	],
	sgTitle: ["Singapore's stack next to the Arabic one", 'منظومة سنغافورة مقابل المنظومة العربية'],
	smallTitle: ['Countries without frontier labs that built national stacks', 'دول بلا مختبرات رائدة بنت منظومات وطنية'],
	lessons: ['Six lessons for an Arabic or Syrian effort', 'ستة دروس لجهد عربي أو سوري'],
	ucTitle: ['Tools by use case', 'الأدوات حسب حالة الاستخدام'],
	ucLead: ['The same catalogue grouped by what you want an agent to do.', 'الفهرس نفسه مجمّعاً حسب ما تريد أن يفعله الوكيل.'],
	exploreTitle: ['Explore the catalogue', 'استكشف الفهرس'],
	contribTitle: ['Build Arabic AI with the community', 'ابنِ الذكاء الاصطناعي العربي مع المجتمع'],
	contribLead: [
		'There are no big or small contributions. A national model, a dialect OCR fine-tune, a 10-hour recording set, a corrected benchmark or one new row in this catalogue all count.',
		'لا توجد مساهمات كبيرة وأخرى صغيرة. نموذج وطني، أو ضبط قارئ نصوص للهجة، أو تسجيلات من 10 ساعات، أو معيار مُصحَّح، أو سطر جديد في هذا الفهرس، كلها مساهمات.'
	],
	aboutTitle: ['How entries are scored and checked', 'كيف تُقيَّم المُدخلات ويُتحقق منها'],
	updated: ['Data updated', 'آخر تحديث للبيانات'],
	previewBanner: ['Private preview. Not public yet.', 'نسخة تجريبية خاصة. غير منشورة بعد.'],
	footerData: [
		'All data lives in one JSON file. Every number comes from the source linked on its entry.',
		'كل البيانات في ملف JSON واحد. كل رقم مأخوذ من المصدر المرتبط بمُدخله.'
	],
	guideInvoice: ['Build guide: handwritten invoice OCR', 'دليل البناء: قراءة الفواتير المكتوبة يدوياً'],
	openGuide: ['Open the build guide', 'افتح دليل البناء'],
	allLayers: ['All layers', 'كل الطبقات'],
	notFound: ['Nothing matches. Try fewer filters, or propose it as a missing tool.', 'لا نتائج. جرّب مرشحات أقل، أو اقترحه كأداة ناقصة.'],
	keyHint: ['Press / to search', 'اضغط / للبحث'],
	relatedLangsTitle: ['Arabic tools serve other communities', 'الأدوات العربية تخدم مجتمعات أخرى'],
	relatedLangsLead: [
		'Persian, Urdu, Pashto and Kurdish share the Arabic script; Maltese and Hebrew are related languages that gain from Arabic models through transliteration.',
		'الفارسية والأردية والبشتو والكردية تشترك في الخط العربي، والمالطية والعبرية لغتان قريبتان تستفيدان من النماذج العربية عبر النقحرة.'
	]
} satisfies Record<string, [string, string]>;

export type Key = keyof typeof S;

function initial(): Lang {
	try {
		const v = localStorage.getItem('lang');
		if (v === 'ar' || v === 'en') return v;
	} catch {}
	return 'en';
}

class I18n {
	lang = $state<Lang>('en');
	get dir() {
		return this.lang === 'ar' ? 'rtl' : 'ltr';
	}
	load() {
		this.set(initial());
	}
	set(l: Lang) {
		this.lang = l;
		try {
			localStorage.setItem('lang', l);
		} catch {}
		if (typeof document !== 'undefined') {
			document.documentElement.lang = l;
			document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
		}
	}
	toggle() {
		this.set(this.lang === 'ar' ? 'en' : 'ar');
	}
	t = (k: Key) => S[k][this.lang === 'ar' ? 1 : 0];
	/** pick from an {en, ar} object or two strings */
	p = (en: string | { en: string; ar: string } | undefined, ar?: string) => {
		if (en == null) return '';
		if (typeof en === 'object') return this.lang === 'ar' ? en.ar : en.en;
		return this.lang === 'ar' && ar ? ar : en;
	};
}

export const i18n = new I18n();
