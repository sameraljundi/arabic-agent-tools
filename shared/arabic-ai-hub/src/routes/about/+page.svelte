<script lang="ts">
	import { data } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	const ar = $derived(i18n.lang === 'ar');
	const rub: [string, string, string, string, string, string][] = [
		['Arabic quality', 'جودة العربية', 'Fails basic Arabic tasks or no Arabic results published', 'Usable, clearly behind the English equivalent', 'At or near the best English equivalent on public benchmarks', ''],
		['Dialect coverage', 'تغطية اللهجات', 'MSA only, or poor on it', 'MSA plus one or two dialects (often Egyptian or Gulf)', 'MSA plus Levantine, Gulf, Egyptian and Maghrebi, tested', ''],
		['Openness and licence', 'الانفتاح والترخيص', 'Closed, no API or research-only', 'Open weights with restrictions, or a paid API', 'Permissive licence (Apache 2.0, MIT) or free and self-hostable', ''],
		['Maturity and support', 'النضج والدعم', 'Paper code, unmaintained', 'Maintained, thin docs, few production users', 'Actively released, documented, used in production', '']
	];
</script>

<svelte:head><title>{i18n.t('aboutTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('aboutTitle')}</h1>
	<p class="lead">{ar ? 'لكل مُدخل أربع درجات من 1 إلى 5، والدرجة الإجمالية متوسطها البسيط.' : 'Every entry gets four scores from 1 to 5, and the overall score is their plain average.'}</p>
	<table class="stack">
		<thead><tr><th>{ar ? 'البُعد' : 'Dimension'}</th><th>1</th><th>3</th><th>5</th></tr></thead>
		<tbody>{#each rub as r (r[0])}<tr><td><b>{ar ? r[1] : r[0]}</b></td><td dir="ltr">{r[2]}</td><td dir="ltr">{r[3]}</td><td dir="ltr">{r[4]}</td></tr>{/each}</tbody>
	</table>
	<ul class="pts">
		<li><b>4+</b> {ar ? 'جاهز للاستخدام في وكيل اليوم.' : 'Ready to use in an agent today.'}</li>
		<li><b>3–3.75</b> {ar ? 'قابل للاستخدام مع جهد إضافي (ضبط، أغلفة، تقييم).' : 'Usable with extra work (fine-tuning, wrappers, evaluation).'}</li>
		<li><b>&lt; 3</b> {ar ? 'يحتاج تطويراً حقيقياً قبل أن يحمل وكيلاً في الإنتاج.' : 'Needs real development before it can carry a production agent.'}</li>
		<li>{ar ? 'لقراءة النصوص والبيانات، يقيس عمود اللهجات التغطية (مطبوع، خط يد، تشكيل، اتساع اللهجات).' : 'For OCR and datasets, the dialect column scores coverage instead (print, handwriting, diacritics, dialect breadth).'}</li>
		<li>{ar ? 'حيث لا توجد أدلة منشورة، قُيِّم البُعد بتحفظ.' : 'Where a dimension had no published evidence, it was scored conservatively.'}</li>
		<li>{ar ? 'الاستقلالية تعني أن الجهة المقيِّمة لا تبيع نموذجاً عربياً منافساً.' : 'Independent means the evaluator does not sell a competing Arabic model.'}</li>
	</ul>
	<h2 class="sec">{ar ? 'روابط التجربة' : 'Try-it links'}</h2>
	<ul class="pts">
		<li><b>✓ {i18n.t('verified')}</b>: {ar ? 'فتحنا الصفحة وتأكدنا من المعرّف والترخيص وطريقة الاستخدام.' : 'we opened the page and checked the repository ID, licence and usage.'}</li>
		<li><b>↗ {i18n.t('linked')}</b>: {ar ? 'رابط مذكور في الصفحة الرسمية لم نفتحه بأنفسنا (مثل عروض Spaces أو دفاتر Colab التي تولدها Hugging Face).' : 'listed on the official page but not opened by us (for example Spaces or the Colab notebooks Hugging Face generates).'}</li>
		<li>{ar ? 'دفاتر Jupyter مولدة من كود البدء السريع، المأخوذ من بطاقة النموذج الرسمية. النماذج الكبيرة تحتاج معالج رسوميات.' : 'Notebooks are generated from the quickstart code, which follows the official model card. Large models need a GPU.'}</li>
	</ul>
	<h2 class="sec">{ar ? 'المصدر' : 'Source'}</h2>
	<p>{ar ? 'البيانات من فهرس «أدوات الذكاء الاصطناعي العربي لبناء الوكلاء»، بتاريخ ' : 'Data comes from the catalogue "Arabic AI tools for building agents", dated '}{data.meta.updated}. {ar ? 'لكل مُدخل رابط مصدره.' : 'Each entry links its own source.'}</p>
</div>

<style>
	.page { padding-top: 28px; }
	.sec { margin-top: 36px; }
	.pts { display: grid; gap: 8px; margin-top: 16px; max-width: 85ch; }
</style>
