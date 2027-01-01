<script lang="ts">
	import { entries, data, ACCESS, DIALECT_FAMILIES, fmt, tier } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
	const all = entries.filter((e) => e.kind === 'dataset' || e.kind === 'benchmark');
	let commercial = $state(false);
	let type = $state('');
	const types = [...new Set(all.map((e) => e.dtype).filter(Boolean))] as string[];
	const list = $derived(
		all
			.filter((e) => (!commercial || e.scores?.openness === 5 || e.access === 'open-source' && /apache|cc by 4|mit/i.test(e.licence)) && (!type || e.dtype === type))
			.sort((a, b) => (b.scores?.overall ?? 0) - (a.scores?.overall ?? 0))
	);
</script>

<svelte:head><title>{i18n.t('datasetsTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('datasetsTitle')}</h1>
	<p class="lead">{i18n.t('datasetsLead')}</p>
	<p class="callout"><b>{i18n.lang === 'ar' ? 'ما يستحق البناء أولاً:' : 'Most worth building:'}</b> {i18n.p(data.dataPriorities)} <a href={resolve('/gaps')}>{i18n.t('navGaps')}</a></p>
	<div class="row filt">
		<label class="row small">{i18n.t('dtype')}
			<select id="ds-type" bind:value={type}><option value="">{i18n.t('any')}</option>{#each types as t (t)}<option value={t}>{t}</option>{/each}</select>
		</label>
		<label class="check"><input id="ds-com" type="checkbox" bind:checked={commercial} />{i18n.t('commercialOk')}</label>
		<span class="muted small"><b class="num">{list.length}</b> {i18n.t('results')}</span>
	</div>
	<table class="stack">
		<thead><tr><th>{i18n.t('navDatasets')}</th><th>{i18n.t('dtype')}</th><th>{i18n.t('size')}</th><th>{i18n.t('licence')}</th><th>{i18n.t('covers')}</th><th>{i18n.t('overall')}</th></tr></thead>
		<tbody>
			{#each list as e (e.id)}
				<tr>
					<td><a href={resolve('/models/[id]', { id: e.id })}><b>{e.name}</b></a><br /><span class="small muted">{i18n.lang === 'ar' ? e.summaryAr : e.summary}</span></td>
					<td dir="auto">{e.dtype ?? '–'}</td>
					<td dir="auto" class="small">{e.size}</td>
					<td dir="auto" class="small">{e.licence}</td>
					<td class="small">{e.dialects.map((d) => i18n.p(DIALECT_FAMILIES[d] ?? { en: d, ar: d })).join(', ')}</td>
					<td>{#if e.scores}<Tier score={e.scores.overall} showLabel={false} />{:else}–{/if}</td>
				</tr>
			{/each}
		</tbody>
	</table>
	<h2 class="sec">{i18n.t('dataTypesTitle')}</h2>
	<p class="lead">{i18n.t('dataTypesLead')}</p>
	<table class="stack">
		<thead><tr><th>{i18n.t('dtype')}</th><th>{i18n.lang === 'ar' ? 'يُستخدم لـ' : 'Used for'}</th><th>{i18n.lang === 'ar' ? 'أمثلة عربية' : 'Arabic examples'}</th><th>{i18n.t('pipeMissing')}</th><th>{i18n.t('availability')}</th></tr></thead>
		<tbody>
			{#each data.dataTypes as t (t.en)}
				<tr><td><b>{i18n.lang === 'ar' ? t.ar : t.en}</b></td><td dir="ltr" class="small">{t.use}</td><td dir="ltr" class="small">{t.examples}</td><td dir="ltr" class="small">{t.gap}</td><td><Tier score={t.score} showLabel={false} /></td></tr>
			{/each}
		</tbody>
	</table>
	<p class="small muted note">{i18n.lang === 'ar' ? 'للبحث أبعد من هذه القائمة: Masader يفهرس أكثر من 600 مجموعة بيانات عربية.' : 'To search beyond this list, Masader catalogues 600+ Arabic datasets with dialect tags.'}</p>
</div>

<style>
	.page { padding-top: 28px; }
	.callout { border-inline-start: 4px solid var(--accent); background: var(--bg2); padding: 12px 16px; border-radius: 8px; max-width: 90ch; }
	.sec { margin-top: 40px; }
	.filt { margin: 10px 0 16px; gap: 18px; }
</style>
