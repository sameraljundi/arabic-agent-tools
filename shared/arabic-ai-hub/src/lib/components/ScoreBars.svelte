<script lang="ts">
	import type { Scores } from '#lib/data';
	import { tier, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	let { s, compact = false }: { s: Scores; compact?: boolean } = $props();
	const rows = $derived([
		{ k: i18n.t('quality'), v: s.quality },
		{ k: s.dialectsLabel ? i18n.t('coverage') : i18n.t('dialects'), v: s.dialects },
		{ k: i18n.t('openness'), v: s.openness },
		{ k: i18n.t('maturity'), v: s.maturity }
	]);
</script>

<div class="bars" class:compact>
	{#each rows as r (r.k)}
		<div class="r">
			<span class="k">{r.k}</span>
			<div class="bar" role="img" aria-label="{r.k} {r.v} / 5"><i style="width:{(r.v / 5) * 100}%;background:var(--{tier(r.v) === 'none' ? 'muted' : tier(r.v)})"></i></div>
			<span class="v num">{fmt(r.v, i18n.lang)}</span>
		</div>
	{/each}
</div>

<style>
	.bars { display: grid; gap: 7px; }
	.r { display: grid; grid-template-columns: 8.5em minmax(0, 1fr) 2.2em; gap: 10px; align-items: center; font-size: 13.5px; }
	.compact .r { grid-template-columns: 7em minmax(0, 1fr) 2em; font-size: 12.5px; gap: 8px; }
	.k { color: var(--muted); }
	.v { text-align: end; font-weight: 600; }
</style>
