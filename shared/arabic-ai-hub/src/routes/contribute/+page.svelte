<script lang="ts">
	import { data } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Dialog from '#lib/components/Dialog.svelte';
	import CodeBlock from '#lib/components/CodeBlock.svelte';
	let open = $state(false);
	let title = $state('');
	const ar = $derived(i18n.lang === 'ar');
	const ways: { en: string; ar: string; den: string; dar: string }[] = [
		{ en: 'Pick an open project', ar: 'اختر مشروعاً مفتوحاً', den: 'Every gap lists the data needed, effort and a good first step.', dar: 'كل فجوة تذكر البيانات المطلوبة والجهد وخطوة أولى جيدة.' },
		{ en: 'Share a model, dataset or fine-tune', ar: 'شارك نموذجاً أو بيانات أو ضبطاً', den: 'A 10-hour dialect recording set or a small OCR fine-tune counts as much as a national model.', dar: 'تسجيلات لهجة من 10 ساعات أو ضبط صغير لقارئ نصوص يساوي نموذجاً وطنياً.' },
		{ en: 'Check and correct an entry', ar: 'راجع مُدخلاً وصحّحه', den: 'Re-run a benchmark, confirm a licence, or report a broken demo link.', dar: 'أعد تشغيل معيار، أو أكّد ترخيصاً، أو أبلغ عن رابط عرض معطل.' },
		{ en: 'Bring a related language', ar: 'أضف لغة قريبة', den: 'Persian, Urdu, Pashto, Kurdish, Hebrew and Maltese builders can test Arabic tools on their language and share results.', dar: 'يمكن لبناة الفارسية والأردية والبشتو والكردية والعبرية والمالطية اختبار الأدوات العربية على لغاتهم ومشاركة النتائج.' }
	];
	const sample = `{
  "id": "my-syrian-asr",
  "name": "My Syrian Whisper fine-tune",
  "kind": "model",
  "layer": "speech",
  "builder": "Your team",
  "access": "open-weights",
  "licence": "Apache 2.0",
  "summary": "Whisper-large-v3 fine-tuned on 40 hours of Damascene speech.",
  "summaryAr": "Whisper مضبوط على 40 ساعة من اللهجة الدمشقية.",
  "facts": "WER 29% on Almieyar's Syrian subset (our test).",
  "scores": { "quality": 3, "dialects": 2, "openness": 5, "maturity": 2, "overall": 3.0 },
  "useCases": ["voice"],
  "dialects": ["levantine", "syrian"],
  "source": "https://…",
  "links": [{ "label": "Model card", "url": "https://…", "kind": "model", "status": "linked" }]
}`;
</script>

<svelte:head><title>{i18n.t('navContribute')} · {i18n.t('brand')}</title></svelte:head>

<section class="band"><div class="wrap hd"><h1>{i18n.t('contribTitle')}</h1><p class="l">{i18n.t('contribLead')}</p></div></section>

<div class="wrap page">
	<div class="grid">
		{#each ways as w (w.en)}
			<article class="card">
				<h3>{ar ? w.ar : w.en}</h3>
				<p class="muted">{ar ? w.dar : w.den}</p>
				<button class="btn small primary" onclick={() => { title = ar ? w.ar : w.en; open = true; }}>{i18n.t('join')}</button>
			</article>
		{/each}
		<article class="card">
			<h3>{ar ? 'سجّل صوتك بلهجتك' : 'Record your voice in your dialect'}</h3>
			<p class="muted">{ar ? 'خمس دقائق بالحلبي أو الحمصي أو الفراتي أو أي لهجة سورية تساعد في بناء أول بيانات كلام مفتوحة لها.' : 'Five minutes in Halabi, Homsi, Furati or any Syrian dialect helps build its first open speech data.'}</p>
			<a class="btn small primary" href={resolve('/record')}>{ar ? 'ابدأ التسجيل' : 'Start recording'}</a>
		</article>
	</div>

	<h2 class="sec" id="related">{i18n.t('relatedLangsTitle')}</h2>
	<p class="muted">{i18n.t('relatedLangsLead')}</p>
	<table class="stack">
		<thead><tr><th>{ar ? 'اللغة' : 'Language'}</th><th>{ar ? 'الصلة بالعربية' : 'Link to Arabic'}</th><th>{ar ? 'ما ينتقل إليها' : 'What carries over'}</th><th>{ar ? 'الدليل' : 'Evidence'}</th></tr></thead>
		<tbody>
			{#each Object.entries(data.relatedLanguages) as [k, l] (k)}
				<tr>
					<td><b>{i18n.p(l)}</b></td>
					<td>{ar ? l.linkAr : l.linkEn}</td>
					<td dir="ltr" class="small">{l.carries}</td>
					<td dir="ltr" class="small">{l.evidence} {#if l.url}<a href={l.url} target="_blank" rel="noopener noreferrer">↗</a>{/if}</td>
				</tr>
			{/each}
		</tbody>
	</table>
	<p class="callout">{i18n.p(data.relatedAdvice)}</p>

	<h2 class="sec">{ar ? 'أضف مُدخلاً إلى ملف البيانات' : 'Add an entry to the data file'}</h2>
	<p class="muted">{ar ? 'كل محتوى الموقع في ملف واحد: src/lib/data/catalogue.json. أضف كائناً مثل هذا مع مصدر لكل رقم.' : 'All site content lives in one file, src/lib/data/catalogue.json. Add an object like this, with a source for every number.'}</p>
	<CodeBlock code={sample} lang="json" />
	<p class="small muted" style="margin-top:12px">{ar ? 'الصفحة تجريبية: أزرار المساعدة لا ترسل شيئاً بعد.' : 'Preview: the help buttons do not send anything yet.'} <a href={resolve('/gaps')}>{i18n.t('navGaps')}</a></p>
</div>

<Dialog bind:open {title} />

<style>
	.hd { padding: 32px 20px 28px; }
	.l { font-size: 18px; max-width: 75ch; }
	.page { padding-top: 26px; }
	.sec { margin-top: 40px; }
	.callout { border-inline-start: 4px solid var(--accent); background: var(--bg2); padding: 12px 16px; border-radius: 8px; margin-top: 14px; }
</style>
