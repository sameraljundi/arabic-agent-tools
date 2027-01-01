<script lang="ts">
	import type { Entry } from '#lib/data';
	import { LAYERS, KINDS, ACCESS, COST, VARIANTS, isValue, hasTry } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { compare } from '#lib/compare.svelte';
	import { resolve } from '$app/paths';
	import Tier from './Tier.svelte';
	let { e }: { e: Entry } = $props();
	const warn = $derived(e.flags.find((f) => f.type === 'accuracy'));
</script>

<article class="card ec">
	<div class="row between top">
		<span class="kind">{i18n.p(KINDS[e.kind])} · {i18n.p(LAYERS[e.layer])}</span>
		<Tier score={e.scores?.overall} showLabel={false} />
	</div>
	<h3><a href={resolve('/models/[id]', { id: e.id })}>{e.name}</a></h3>
	<p class="by muted small">{e.builder}{e.country && e.country !== '—' ? ' · ' + e.country : ''}</p>
	<p class="sum">{i18n.lang === 'ar' ? e.summaryAr : e.summary}</p>
	{#if warn}<p class="warn small">⚠ {i18n.p(warn)}</p>{/if}
	<div class="row chips">
		<span class="chip">{i18n.p(ACCESS[e.access])}</span>
		{#if COST[e.cost]}<span class="chip">{i18n.p(COST[e.cost])}</span>{/if}
		{#if isValue(e)}<span class="chip value">{i18n.t('valuePick')}</span>{/if}
		{#each (e.variants ?? []).slice(0, 2) as v (v)}<span class="chip">{i18n.p(VARIANTS[v] ?? { en: v, ar: v })}</span>{/each}
	</div>
	<div class="row acts">
		{#if hasTry(e)}<a class="btn small primary" href={resolve('/models/[id]', { id: e.id }) + (__PREVIEW__ ? '' : '#try')}>{i18n.t('tryIt')}</a>{/if}
		<button class="btn small" class:on={compare.has(e.id)} aria-pressed={compare.has(e.id)} onclick={() => compare.toggle(e.id)}>
			{compare.has(e.id) ? '✓ ' + i18n.t('inCompare') : '+ ' + i18n.t('addCompare')}
		</button>
	</div>
</article>

<style>
	.ec { display: flex; flex-direction: column; gap: 6px; }
	.kind { font-size: 12.5px; color: var(--muted); }
	h3 { margin: 4px 0 0; font-size: 18px; }
	h3 a { text-decoration: none; }
	h3 a:hover { text-decoration: underline; }
	.by { margin: 0; }
	.sum { margin: 4px 0; flex: 1; font-size: 15px; }
	.warn { color: var(--needs); margin: 0; }
	.chips { gap: 6px; }
	.acts { margin-top: 6px; gap: 8px; }
</style>
