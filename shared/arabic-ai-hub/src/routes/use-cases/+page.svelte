<script lang="ts">
	import { data, byId, LAYERS, fmt, tier } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
</script>

<svelte:head><title>{i18n.t('ucTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('ucTitle')}</h1>
	<p class="lead">{i18n.t('ucLead')} {i18n.t('homeUseCasesLead')}</p>
	<div class="grid wide">
		{#each data.useCases as u (u.id)}
			<article class="card uc" id={'uc-' + u.id}>
				<div class="row between"><h2>{i18n.p(u)}</h2>{#if u.readiness != null}<Tier score={u.readiness} />{/if}</div>
				<p class="small muted">{u.layers.map((l) => i18n.p(LAYERS[l])).join(' · ')}</p>
				<h3>{i18n.t('bestTools')}</h3>
				<ul>
					{#each u.best as id (id)}
						{@const e = byId.get(id)}
						{#if e}<li><a href={resolve('/models/[id]', { id })}>{e.name}</a> <span class="num muted small">{e.scores ? fmt(e.scores.overall, i18n.lang) : ''}</span></li>{/if}
					{/each}
				</ul>
				<p class="weak"><b>{i18n.t('weakest')}:</b> {i18n.lang === 'ar' ? u.weakAr : u.weakEn}</p>
				<div class="row">
					<a class="btn small primary" href={resolve('/choose') + (__PREVIEW__ ? '' : '?use=' + u.id)}>{i18n.t('navChoose')}</a>
					<a class="btn small" href={resolve('/explore') + (__PREVIEW__ ? '' : '?uc=' + u.id)}>{i18n.t('seeAll')}</a>
				</div>
			</article>
		{/each}
	</div>
</div>

<style>
	.page { padding-top: 28px; }
	.uc h2 { font-size: 21px; }
	.uc ul { margin: 0 0 10px; padding-inline-start: 1.1em; }
	.weak { border-inline-start: 4px solid var(--accent); padding-inline-start: 10px; font-size: 14.5px; }
</style>
