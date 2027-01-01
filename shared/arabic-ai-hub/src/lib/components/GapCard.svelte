<script lang="ts">
	import type { Gap } from '#lib/data';
	import { byId, LAYERS } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	let { g, onjoin, full = false }: { g: Gap; onjoin?: (g: Gap) => void; full?: boolean } = $props();
	const ar = $derived(i18n.lang === 'ar');
	const sizeAr: Record<string, string> = { Large: 'كبيرة', Medium: 'متوسطة', Small: 'صغيرة' };
</script>

<article class="card gc" id={'gap-' + g.id}>
	<div class="row between">
		<span class="muted small">{i18n.p(LAYERS[g.layer])}</span>
		<span class="row" style="gap:6px">
			{#if g.starter}<span class="chip value">{i18n.t('gapStarter')}</span>{/if}
			<span class="chip {g.size === 'Large' ? 'needs' : g.size === 'Medium' ? 'usable' : 'ready'}">{ar ? 'فجوة ' + sizeAr[g.size] : g.size + ' gap'}</span>
		</span>
	</div>
	<h3>{ar ? g.titleAr : g.titleEn}</h3>
	<p class="why">{ar ? g.whyAr : g.whyEn}</p>
	<dl>
		<dt>{i18n.t('gapEffort')}</dt><dd>{ar ? g.effortAr : g.effortEn}</dd>
		<dt>{i18n.t('gapData')}</dt><dd>{ar ? g.dataAr : g.dataEn}</dd>
		<dt>{i18n.t('gapFirst')}</dt><dd><b>{ar ? g.firstAr : g.firstEn}</b></dd>
		{#if full}
			<dt>{i18n.t('gapBuild')}</dt><dd>{ar ? g.buildAr : g.buildEn}</dd>
			<dt>{i18n.t('gapBestToday')}</dt><dd dir="ltr" class="ltr">{g.best}</dd>
			<dt>{i18n.t('skillsLabel')}</dt><dd>{g.skills.map((s) => i18n.t(('skill_' + s) as any)).join(' · ')}</dd>
		{/if}
	</dl>
	{#if full}
		<div class="row rel">
			{#each g.related as r (r)}
				{@const e = byId.get(r)}
				{#if e}<a class="chip" href={resolve('/models/[id]', { id: r })}>{e.name}</a>{/if}
			{/each}
		</div>
	{/if}
	<div class="row acts">
		{#if onjoin}<button class="btn small primary" onclick={() => onjoin(g)}>{i18n.t('join')}</button>{/if}
		{#if g.guide}<a class="btn small" href={resolve('/guides/invoice-ocr')}>{i18n.t('openGuide')}</a>{/if}
		{#if !full}<a class="btn small" href={resolve('/gaps') + (__PREVIEW__ ? '' : '#gap-' + g.id)}>{i18n.t('seeAll')}</a>{/if}
	</div>
</article>

<style>
	.gc { display: flex; flex-direction: column; gap: 6px; border-top: 4px solid var(--accent); }
	h3 { margin: 2px 0; }
	.why { margin: 0; }
	dl { display: grid; grid-template-columns: max-content minmax(0, 1fr); gap: 4px 12px; margin: 6px 0; font-size: 14px; }
	dt { color: var(--muted); }
	dd { margin: 0; }
	.ltr { text-align: start; unicode-bidi: plaintext; }
	.rel { gap: 6px; }
	.rel .chip { text-decoration: none; }
	.acts { margin-top: auto; padding-top: 8px; }
	@media (max-width: 480px) { dl { grid-template-columns: 1fr; } dd { margin-bottom: 6px; } }
</style>
