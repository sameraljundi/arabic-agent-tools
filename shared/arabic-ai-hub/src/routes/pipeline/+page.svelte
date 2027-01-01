<script lang="ts">
	import { entries, data, byId, LAYERS, fmt, tier } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
	const order = ['Data collection and labelling', 'Cleaning and normalisation', 'OCR and document intake', 'Voice', 'Storage and vector databases', 'Retrieval and RAG', 'Orchestration and tool calling', 'Memory', 'Guardrails', 'Privacy and PII', 'Security', 'Evaluation', 'Monitoring and observability', 'Performance and serving', 'Deployment, DevOps and sovereignty'];
	const rows = order.map((n) => data.pipelineLayers.find((r) => r.en === n)!).filter(Boolean);
	const tools = (layer: string) => entries.filter((e) => e.layer === layer).sort((a, b) => (b.scores?.overall ?? 0) - (a.scores?.overall ?? 0)).slice(0, 5);
	const gapsFor = (layer: string) => data.gaps.filter((g) => g.layer === layer);
	const ar = $derived(i18n.lang === 'ar');
</script>

<svelte:head><title>{i18n.t('navPipeline')} · {i18n.t('brand')}</title></svelte:head>

<section class="band"><div class="wrap hd"><h1>{i18n.t('pipeTitle')}</h1><p class="l">{i18n.t('pipeLead')}</p></div></section>

<div class="wrap page">
	<div class="overview card" aria-label={i18n.t('arabicScore')}>
		{#each rows as r, i (r.en)}
			<a class="ov" href={'#layer-' + i} onclick={(ev) => { ev.preventDefault(); document.getElementById('layer-' + i)?.scrollIntoView({ behavior: 'smooth' }); }}>
				<span class="on">{i + 1}. {ar ? r.ar : r.en}</span>
				<span class="bar"><i style="width:{(r.score / 5) * 100}%;background:var(--{tier(r.score)})"></i></span>
				<b class="num">{fmt(r.score, i18n.lang)}</b>
			</a>
		{/each}
		<p class="small muted wk">{i18n.t('pipeWeakest')}</p>
	</div>

	<ol class="flow">
		{#each rows as r, i (r.en)}
			{@const ts = tools(r.layer)}
			{@const gs = gapsFor(r.layer)}
			<li class="card stage" id={'layer-' + i}>
				<div class="row between">
					<h2>{i + 1}. {ar ? r.ar : r.en}</h2>
					<span title={i18n.t('arabicScore')}><Tier score={r.score} /></span>
				</div>
				<p class="muted" dir="ltr">{r.what}</p>
				<dl>
					<dt>{i18n.t('pipeBest')}</dt><dd dir="ltr">{r.best}</dd>
					<dt>{i18n.t('pipeMissing')}</dt><dd dir="ltr">{r.missing}</dd>
					<dt>{i18n.t('pipeBuild')}</dt><dd dir="ltr">{r.build}</dd>
				</dl>
				{#if r.src}<p class="small"><a href={r.src} target="_blank" rel="noopener noreferrer">{i18n.t('source')} ↗</a></p>{/if}
				{#if ts.length}
					<div class="row chips"><span class="small muted">{i18n.p(LAYERS[r.layer])}:</span>{#each ts as e (e.id)}<a class="chip" href={resolve('/models/[id]', { id: e.id })}>{e.name}</a>{/each}</div>
				{/if}
				{#if gs.length}
					<div class="row chips"><span class="small"><b>{gs.length} {i18n.t('openGaps')}:</b></span>{#each gs as g (g.id)}<a class="chip value" href={resolve('/gaps') + (__PREVIEW__ ? '' : '#gap-' + g.id)}>{ar ? g.titleAr : g.titleEn}</a>{/each}</div>
				{/if}
			</li>
		{/each}
	</ol>

	<h2 class="sec" id="rag">{i18n.t('ragTitle')}</h2>
	<p class="lead">{i18n.t('ragLead')}</p>
	<div class="grid wide">
		{#each data.ragFlavours as f (f.en)}
			<article class="card rf">
				<div class="row between"><h3>{ar ? f.ar : f.en}</h3><Tier score={f.score} showLabel={false} /></div>
				<p class="small muted" dir="ltr">{f.what}</p>
				<p class="small" dir="ltr"><b>{i18n.t('evidence')}:</b> {f.evidence} <a href={f.src} target="_blank" rel="noopener noreferrer">↗</a></p>
				<p class="small adv" dir="ltr"><b>{i18n.t('advice')}:</b> {f.advice}</p>
				{#if f.tools.length}<div class="row chips">{#each f.tools as id (id)}{@const e = byId.get(id)}{#if e}<a class="chip" href={resolve('/models/[id]', { id })}>{e.name}</a>{/if}{/each}</div>{/if}
			</article>
		{/each}
	</div>
</div>

<style>
	.hd { padding: 32px 20px 28px; }
	.l { font-size: 18px; max-width: 80ch; }
	.page { padding-top: 26px; }
	.overview { display: grid; gap: 4px; margin-bottom: 24px; }
	.ov { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(80px, 1fr) 2.6em; gap: 12px; align-items: center; padding: 6px 4px; border-radius: 6px; text-decoration: none; font-size: 14.5px; }
	.ov:hover { background: var(--bg2); }
	.ov b { text-align: end; }
	.wk { margin: 10px 0 0; }
	.flow { list-style: none; margin: 0; padding: 0; display: grid; gap: 14px; }
	.stage h2 { font-size: 21px; margin: 0; }
	.stage p { margin: 6px 0; }
	dl { display: grid; grid-template-columns: max-content minmax(0, 1fr); gap: 6px 14px; margin: 10px 0; font-size: 14.5px; }
	dt { color: var(--muted); font-weight: 600; }
	dd { margin: 0; text-align: start; }
	.chips { gap: 6px; margin-top: 6px; }
	.chips .chip { text-decoration: none; white-space: normal; }
	.sec { margin-top: 44px; }
	.rf p { margin: 6px 0; }
	.adv { border-inline-start: 3px solid var(--accent); padding-inline-start: 8px; }
	@media (max-width: 600px) { dl { grid-template-columns: 1fr; } dd { margin-bottom: 6px; } .ov { grid-template-columns: minmax(0, 1fr) 2.6em; } .ov .bar { grid-column: 1 / -1; grid-row: 2; } }
</style>
