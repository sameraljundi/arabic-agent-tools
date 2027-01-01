<script lang="ts">
	import { data, LAYERS, KINDS, ACCESS, COST, DIALECT_FAMILIES, VARIANTS, isValue, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { compare } from '#lib/compare.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
	import ScoreBars from '#lib/components/ScoreBars.svelte';
	import TryPanel from '#lib/components/TryPanel.svelte';
	import GapCard from '#lib/components/GapCard.svelte';
	import Dialog from '#lib/components/Dialog.svelte';
	let { data: d } = $props();
	const e = $derived(d.e);
	const gaps = $derived(data.gaps.filter((g) => g.related.includes(e.id)));
	const ucs = $derived(data.useCases.filter((u) => e.useCases.includes(u.id)));
	let join = $state(false);
</script>

<svelte:head><title>{e.name} · {i18n.t('brand')}</title></svelte:head>

<section class="band head">
	<div class="wrap">
		<p class="crumb small"><a href={resolve('/explore')}>{i18n.t('navExplore')}</a> / {i18n.p(LAYERS[e.layer])}</p>
		<div class="row between">
			<h1 dir="auto">{e.name}</h1>
			<Tier score={e.scores?.overall} />
		</div>
		<p class="sum">{i18n.lang === 'ar' ? e.summaryAr : e.summary}</p>
		<div class="row">
			<span class="chip">{i18n.p(KINDS[e.kind])}</span>
			<span class="chip">{i18n.p(ACCESS[e.access])}</span>
			{#if COST[e.cost]}<span class="chip">{i18n.p(COST[e.cost])}</span>{/if}
			{#if isValue(e)}<span class="chip value">{i18n.t('valuePick')}</span>{/if}
			{#each e.variants ?? [] as v (v)}<span class="chip">{i18n.p(VARIANTS[v] ?? { en: v, ar: v })}</span>{/each}
			<button class="btn small" class:on={compare.has(e.id)} aria-pressed={compare.has(e.id)} onclick={() => compare.toggle(e.id)}>
				{compare.has(e.id) ? '✓ ' + i18n.t('inCompare') : '+ ' + i18n.t('addCompare')}
			</button>
		</div>
	</div>
</section>

<div class="wrap body">
	<div class="main">
		{#each e.flags as fl (fl.en)}
			<div class="flag {fl.type}" role="note"><b>{fl.type === 'accuracy' ? i18n.t('warnAccuracy') : i18n.t('warnSafety')}:</b> {i18n.p(fl)}</div>
		{/each}
		<TryPanel {e} />
		<section>
			<h2>{i18n.t('facts')}</h2>
			<p dir="ltr" class="facts">{e.facts}</p>
			{#if i18n.lang === 'ar'}<p class="small muted">{i18n.t('factsEnNote')}</p>{/if}
			{#if e.costNote}<p><b>{i18n.t('cost')}:</b> <span dir="ltr">{e.costNote}</span></p>{/if}
			<p class="small"><b>{i18n.t('source')}:</b> <a href={e.source} target="_blank" rel="noopener noreferrer" dir="ltr">{e.source.replace(/^https?:\/\//, '').slice(0, 70)}</a></p>
		</section>
		{#if gaps.length}
			<section>
				<h2>{i18n.t('relatedGaps')}</h2>
				<div class="grid wide">{#each gaps as g (g.id)}<GapCard {g} onjoin={() => (join = true)} />{/each}</div>
			</section>
		{/if}
	</div>
	<aside class="side">
		{#if e.scores}
			<div class="card">
				<h3>{i18n.t('scores')}</h3>
				<p class="big num">{fmt(e.scores.overall, i18n.lang)}<span class="muted"> / 5</span></p>
				<ScoreBars s={e.scores} />
				<p class="small muted rub"><a href={resolve('/about')}>{i18n.t('aboutTitle')}</a></p>
			</div>
		{/if}
		<div class="card">
			<dl>
				<dt>{i18n.t('builder')}</dt><dd dir="auto">{e.builder}</dd>
				<dt>{i18n.t('country')}</dt><dd>{e.country}</dd>
				<dt>{i18n.t('licence')}</dt><dd dir="auto">{e.licence}</dd>
				{#if e.size && e.size !== 'n/a'}<dt>{i18n.t('size')}</dt><dd dir="auto">{e.size}</dd>{/if}
				{#if e.dtype}<dt>{i18n.t('dtype')}</dt><dd dir="auto">{e.dtype}</dd>{/if}
			</dl>
		</div>
		{#if ucs.length}
			<div class="card">
				<h3>{i18n.t('usedFor')}</h3>
				<ul class="plain">{#each ucs as u (u.id)}<li>{i18n.p(u)}</li>{/each}</ul>
			</div>
		{/if}
		<div class="card">
			<h3>{i18n.t('covers')}</h3>
			<div class="row">{#each e.dialects as dl (dl)}<span class="chip">{i18n.p(DIALECT_FAMILIES[dl] ?? { en: dl, ar: dl })}</span>{/each}</div>
		</div>
		{#if e.reuse.length}
			<div class="card">
				<h3>{i18n.t('reuse')}</h3>
				<div class="row">{#each e.reuse as r (r)}<span class="chip">{i18n.p(data.relatedLanguages[r])}</span>{/each}</div>
				<p class="small muted" style="margin-top:8px">{i18n.t('reuseNote')}</p>
			</div>
		{/if}
	</aside>
</div>

<Dialog bind:open={join} />

<style>
	.head { padding: 26px 0 24px; }
	.crumb a { color: inherit; }
	.head h1 { margin: 6px 0; }
	.sum { font-size: 18px; max-width: 70ch; }
	.body { display: grid; grid-template-columns: minmax(0, 1fr) 330px; gap: 28px; padding-top: 26px; align-items: start; }
	.main { display: grid; gap: 28px; }
	.side { display: grid; gap: 14px; }
	.flag { border-inline-start: 4px solid var(--needs); background: var(--bg2); padding: 10px 14px; border-radius: 8px; }
	.flag.safety { border-color: var(--usable); }
	.facts { font-size: 15.5px; text-align: start; }
	.big { font: 600 40px/1 var(--head); margin: 0 0 12px; }
	.big span { font-size: 18px; }
	.rub { margin: 10px 0 0; }
	dl { display: grid; grid-template-columns: max-content minmax(0, 1fr); gap: 6px 12px; margin: 0; font-size: 14px; }
	dt { color: var(--muted); }
	dd { margin: 0; }
	.plain { margin: 0; padding-inline-start: 1.1em; font-size: 14.5px; }
	@media (max-width: 900px) { .body { grid-template-columns: 1fr; } }
</style>
