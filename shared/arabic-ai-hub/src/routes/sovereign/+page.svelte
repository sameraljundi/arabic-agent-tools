<script lang="ts">
	import { data, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import Tier from '#lib/components/Tier.svelte';
	const ar = $derived(i18n.lang === 'ar');
	const lessons: [string, string][] = [
		['Adapt, don’t start from scratch. Singapore, Estonia, Finland’s Poro 2, Thailand, Egypt’s Karnak and Qatar’s Fanar all continue training an open base.', 'كيّف ولا تبدأ من الصفر: سنغافورة وإستونيا وPoro 2 الفنلندي وتايلاند وكرنك المصري وفنار القطري كلها تواصل تدريب نموذج مفتوح.'],
		['Switch base models when better ones arrive. Singapore moved SEA-LION from Llama and Gemma to Qwen in Nov 2025.', 'بدّل النموذج الأساسي عند ظهور أفضل منه: نقلت سنغافورة SEA-LION من Llama وGemma إلى Qwen في نوفمبر 2025.'],
		['Fund the whole stack: a native-speaker benchmark, a guard model, an open speech corpus.', 'موّل المنظومة كاملة: معيار بمتحدثين أصليين، ونموذج حماية، ومدونة كلام مفتوحة.'],
		['License data collectively, as GPT-NL did with Dutch publishers. A Syrian legal AI could license from legal publishers and bar associations.', 'رخّص البيانات جماعياً كما فعل GPT-NL مع الناشرين الهولنديين. يمكن لذكاء قانوني سوري الترخيص من الناشرين القانونيين ونقابات المحامين.'],
		['Make government the first user, as Singapore’s AI Guardian, Dutch municipalities and India’s Army did.', 'اجعل الحكومة أول مستخدم، كما في AI Guardian السنغافوري والبلديات الهولندية والجيش الهندي.'],
		['Plan for distribution, not only training. India funded 12 builders and only one reached real scale.', 'خطط للتوزيع لا للتدريب فقط: موّلت الهند 12 جهة ووصلت واحدة فقط إلى انتشار حقيقي.']
	];
</script>

<svelte:head><title>{i18n.t('navSovereign')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('sovTitle')}</h1>
	<p class="lead">{i18n.t('sovLead')}</p>
	<div class="grid">
		{#each data.countries as c (c.en)}
			<article class="card" class:arab={c.arab}>
				<div class="row between"><h3>{ar ? c.ar : c.en}</h3><Tier score={c.overall} showLabel={false} /></div>
				<p class="small muted" dir="ltr">{c.prog}</p>
				<p class="small" dir="ltr">{c.what}</p>
				<a class="small" href={c.url} target="_blank" rel="noopener noreferrer">{ar ? 'المصدر' : 'Source'} ↗</a>
			</article>
		{/each}
	</div>
	<p class="small muted">{ar ? 'لم نجد برنامجاً وطنياً في سوريا أو الأردن أو العراق أو لبنان أو المغرب العربي.' : 'No national programme was found in Syria, Jordan, Iraq, Lebanon or the Maghreb.'}</p>

	<h2 class="sec">{i18n.t('sgTitle')}</h2>
	<p class="muted">{ar ? 'برنامج واحد بـ70 مليون دولار سنغافوري (أُعلن في 4 ديسمبر 2023) أدارته IMDA وAI Singapore وA*STAR.' : 'One S$70M programme announced on 4 December 2023, run by IMDA, AI Singapore and A*STAR.'}</p>
	<table class="stack">
		<thead><tr><th>{i18n.t('layer')}</th><th>{ar ? 'أداة سنغافورة' : 'Singapore tool'}</th><th>{ar ? 'الدرجة' : 'Score'}</th><th>{ar ? 'المقابل العربي' : 'Arabic equivalent'}</th><th>{ar ? 'من يتقدم' : 'Who is ahead'}</th></tr></thead>
		<tbody>
			{#each data.singapore as r (r.layer)}
				<tr>
					<td><b dir="ltr">{r.layer}</b></td>
					<td><a href={r.url} target="_blank" rel="noopener noreferrer" dir="ltr">{r.sg}</a><br /><span class="small muted" dir="ltr">{r.facts}</span></td>
					<td><Tier score={r.sgScore} showLabel={false} /></td>
					<td dir="ltr" class="small">{r.arab}</td>
					<td dir="ltr" class="small"><b>{r.ahead}</b></td>
				</tr>
			{/each}
		</tbody>
	</table>

	<h2 class="sec">{i18n.t('smallTitle')}</h2>
	<div class="grid">
		{#each data.smallCountries as c (c.en)}
			<article class="card">
				<div class="row between"><h3>{ar ? c.ar : c.en}</h3><Tier score={c.overall} showLabel={false} /></div>
				<p class="small"><b dir="ltr">{c.built}</b></p>
				<p class="small" dir="ltr">{c.how}</p>
				<p class="small muted" dir="ltr">{c.cost}</p>
				<div class="row small"><a href={c.url} target="_blank" rel="noopener noreferrer">{ar ? 'المصدر' : 'Source'} ↗</a>{#if c.try}<a href={c.try} target="_blank" rel="noopener noreferrer">{ar ? 'بطاقة النموذج' : 'Model card'} ↗</a>{/if}</div>
			</article>
		{/each}
	</div>

	<h2 class="sec">{i18n.t('lessons')}</h2>
	<ol class="lessons">{#each lessons as l, i (i)}<li>{ar ? l[1] : l[0]}</li>{/each}</ol>
</div>

<style>
	.page { padding-top: 28px; }
	.sec { margin-top: 44px; }
	.arab { border-top: 4px solid var(--sky); }
	.card p { margin: 4px 0; }
	.lessons { display: grid; gap: 10px; max-width: 90ch; font-size: 16.5px; }
</style>
