<script lang="ts">
	import { data, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
	const rows = data.dialects;
	const ar = $derived(i18n.lang === 'ar');
	const famAr: Record<string, string> = { Gulf: 'خليجية', Maghrebi: 'مغاربية', Levantine: 'شامية', Iraqi: 'عراقية', Egyptian: 'مصرية', Sudanese: 'سودانية' };
	function col(w: number | null) {
		if (w == null) return 'var(--bg2)';
		if (w <= 30) return 'var(--ready)';
		if (w <= 40) return 'var(--usable)';
		return 'var(--needs)';
	}
</script>

<svelte:head><title>{i18n.t('dialectsTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('dialectOneTitle')}</h1>
	<p class="lead">{i18n.t('dialectOneLead')}</p>
	<table class="stack">
		<thead><tr><th>{i18n.t('dialect')}</th><th>{i18n.t('textData')}</th><th>{i18n.t('speechData')}</th><th>{i18n.t('bestWer')}</th><th>{i18n.t('cloudLocale')}</th><th>{i18n.t('readiness')}</th></tr></thead>
		<tbody>
			{#each data.dialectReadiness as d (d.en)}
				<tr>
					<td><b>{i18n.lang === 'ar' ? d.ar : d.en}</b><br /><span class="small muted">{i18n.lang === 'ar' ? famAr[d.family] ?? d.family : d.family}</span></td>
					<td dir="ltr" class="small">{d.text}</td>
					<td dir="ltr" class="small">{d.speech}</td>
					<td dir="ltr" class="small num">{d.wer}</td>
					<td dir="ltr" class="small">{d.cloud}</td>
					<td><Tier score={d.score} showLabel={false} /></td>
				</tr>
			{/each}
		</tbody>
	</table>

	<h2 class="sec" id="syria">{ar ? 'اللهجات السورية بالتفصيل' : 'Syrian dialects, city by city'}</h2>
	<p class="lead">{ar ? '«الشامية» وحدها لا تكفي: الحلبية والحمصية والفراتية والجزراوية تختلف في الأصوات والمفردات. مدونة «نبرة» هي الوحيدة الموسومة حسب اللهجة، وهي نصية فقط، ولا توجد بيانات كلام مفتوحة لأي لهجة فرعية.' : '"Levantine" alone isn\'t enough: Halabi, Homsi, Furati and Jaziri differ in sounds and words. Nabra is the only dataset labelled by variety, and it is text only. No sub-dialect has open speech data of its own.'}</p>
	<div class="grid syr">
		{#each data.syrianSubDialects as d (d.en)}
			<article class="card sy">
				<div class="row between"><h3>{ar ? d.ar : d.en}</h3><Tier score={d.score} showLabel={false} /></div>
				<p class="small muted">{ar ? d.where_ar : d.where_en}</p>
				<p class="small"><b>{i18n.t('textData')}:</b> <span dir="auto">{ar ? d.text_ar : d.text_en}</span></p>
				<p class="small"><b>{i18n.t('speechData')}:</b> <span dir="auto">{ar ? d.speech_ar : d.speech_en}</span></p>
				{#if d.sources?.length}<p class="small src">{#each d.sources as u, i (u)}<a href={u} target="_blank" rel="noopener noreferrer">{ar ? 'مصدر' : 'Source'} {i + 1}</a> {/each}</p>{/if}
			</article>
		{/each}
	</div>
	<h3 class="sub">{ar ? 'مجموعات البيانات السورية' : 'Syrian datasets'}</h3>
	<table class="stack">
		<thead><tr><th>{ar ? 'المجموعة' : 'Dataset'}</th><th>{ar ? 'النوع' : 'Type'}</th><th>{ar ? 'الحجم' : 'Size'}</th><th>{ar ? 'الترخيص' : 'Licence'}</th><th>{ar ? 'ملاحظة' : 'Note'}</th></tr></thead>
		<tbody>
			{#each data.syrianDatasets as x (x.name)}
				<tr><td><a href={x.url} target="_blank" rel="noopener noreferrer"><b dir="ltr">{x.name}</b></a></td><td class="small" dir="auto">{ar ? x.type_ar : x.type_en}</td><td class="small" dir="ltr">{x.size}</td><td class="small" dir="ltr">{x.licence}</td><td class="small" dir="auto">{ar ? x.note_ar : x.note_en}</td></tr>
			{/each}
		</tbody>
	</table>
	<div class="callout card">
		<p><b>{ar ? 'خطة جمع الأصوات' : 'Plan to collect voices'}:</b> {ar ? data.syrianCollectionPlan.summary_ar : data.syrianCollectionPlan.summary_en}</p>
		<div class="row"><a class="btn primary" href={resolve('/record')}>{ar ? 'سجّل صوتك واطّلع على الخطة' : 'Record your voice and see the plan'}</a></div>
	</div>

	<h2 class="sec">{i18n.t('dialectsTitle')}</h2>
	<p class="lead">{i18n.t('dialectsLead')}</p>
	<div class="legend small row">
		<span><i style="background:var(--ready)"></i> ≤ 30%</span><span><i style="background:var(--usable)"></i> 30–40%</span><span><i style="background:var(--needs)"></i> &gt; 40%</span>
	</div>
	<div class="rows">
		{#each rows as r (r.en)}
			<div class="dr">
				<div class="dn"><b>{i18n.lang === 'ar' ? r.ar : r.en}</b><span class="muted small">{i18n.lang === 'ar' ? famAr[r.family] ?? r.family : r.family}</span></div>
				<div class="bars">
					<div class="b"><span class="lab small">{i18n.t('bestSystem')}: <span dir="ltr">{r.bestSystem}</span></span>
						<span class="track"><i style="width:{Math.min(r.best ?? 0, 80) / 0.8}%;background:{col(r.best)}"></i></span><b class="num">{r.best != null ? fmt(r.best, i18n.lang) + '%' : '–'}</b></div>
					<div class="b"><span class="lab small">Whisper-large-v3</span>
						<span class="track"><i style="width:{Math.min(r.whisper ?? 0, 80) / 0.8}%;background:{col(r.whisper)};opacity:.55"></i></span><b class="num">{r.whisper != null ? fmt(r.whisper, i18n.lang) + '%' : '–'}</b></div>
				</div>
				<div class="dd small muted" dir="ltr">{r.data}</div>
			</div>
		{/each}
	</div>
	<p class="small muted">{i18n.lang === 'ar' ? 'المصدر: معيار Almieyar (سبتمبر 2026) ومجموعات بيانات اللهجات المذكورة.' : 'Source: Almieyar benchmark (Sept 2026) and the dialect datasets named.'} <a href="https://arxiv.org/pdf/2609.35564" target="_blank" rel="noopener noreferrer">Almieyar</a></p>
	<h2 class="sec">{i18n.t('voiceTitle')}</h2>
	<p class="lead">{i18n.t('voiceLead')}</p>
	<table class="stack">
		<thead><tr><th>{i18n.lang === 'ar' ? 'الجزء' : 'Part'}</th><th>{i18n.t('pipeBest')}</th><th>{i18n.t('evidence')}</th><th>{i18n.t('advice')}</th><th>{i18n.t('readiness')}</th></tr></thead>
		<tbody>
			{#each data.voicePipeline as v (v.en)}
				<tr><td><b>{i18n.lang === 'ar' ? v.ar : v.en}</b></td><td dir="ltr" class="small">{v.best}</td><td dir="ltr" class="small">{v.evidence} {#if v.src}<a href={v.src} target="_blank" rel="noopener noreferrer">↗</a>{/if}</td><td dir="ltr" class="small">{v.advice}</td><td><Tier score={v.score} showLabel={false} /></td></tr>
			{/each}
		</tbody>
	</table>

	<h2 class="sec">{i18n.t('approachTitle')}</h2>
	<p class="lead">{i18n.t('approachLead')}</p>
	<div class="grid wide">
		{#each data.speechApproaches as a (a.en)}
			<article class="card">
				<div class="row between"><h3>{i18n.lang === 'ar' ? a.ar : a.en}</h3><Tier score={a.score} showLabel={false} /></div>
				<p class="small muted" dir="ltr">{a.how}</p>
				<p class="small" dir="ltr">{a.evidence} <a href={a.src} target="_blank" rel="noopener noreferrer">↗</a></p>
				<p class="small" dir="ltr"><b>{a.limits}</b></p>
			</article>
		{/each}
	</div>

	<div class="row" style="margin-top:24px"><a class="btn primary" href={resolve('/choose')}>{i18n.t('navChoose')}</a><a class="btn" href={resolve('/gaps')}>{i18n.t('navGaps')}</a></div>
</div>

<style>
	.page { padding-top: 28px; }
	.sec { margin-top: 44px; }
	.syr { grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); }
	.sy h3 { margin: 0; font-size: 1.05rem; }
	.sy p { margin: 6px 0; }
	.src a { margin-inline-end: 8px; }
	.sub { margin-top: 28px; }
	.callout { margin-top: 18px; background: var(--sky-soft); }
	.legend { gap: 16px; margin-bottom: 10px; }
	.legend i { display: inline-block; width: 12px; height: 12px; border-radius: 3px; vertical-align: -1px; }
	.rows { display: grid; gap: 2px; margin-bottom: 16px; }
	.dr { display: grid; grid-template-columns: 9em minmax(0, 1.4fr) minmax(0, 1fr); gap: 16px; padding: 12px 0; border-bottom: 1px solid var(--line); align-items: center; }
	.dn { display: grid; }
	.bars { display: grid; gap: 6px; }
	.b { display: grid; grid-template-columns: 13em minmax(0, 1fr) 3.6em; gap: 10px; align-items: center; }
	.lab { color: var(--muted); }
	.track { height: 10px; background: var(--bg2); border-radius: 5px; overflow: hidden; }
	.track i { display: block; height: 100%; border-radius: 5px; }
	.b b { text-align: end; }
	.dd { text-align: start; }
	@media (max-width: 800px) {
		.dr { grid-template-columns: 1fr; gap: 6px; }
		.b { grid-template-columns: minmax(0, 1fr) 3.6em; }
		.b .lab { grid-column: 1 / -1; }
	}
</style>
