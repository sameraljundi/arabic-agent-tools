<script lang="ts">
	import { entries, data, search, LAYERS, KINDS, ACCESS, COST, DIALECT_FAMILIES, VARIANTS, isOpen, hasTry } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import EntryCard from '#lib/components/EntryCard.svelte';
	import { onMount } from 'svelte';

	const blank = { q: '', kind: '', layer: '', variant: '', uc: '', dialect: '', access: '', cost: '', min: 0, open: false, tryable: false, hideFlag: false, sort: 'score' };
	let f = $state({ ...blank });

	onMount(() => {
		try {
			const s = JSON.parse(sessionStorage.getItem('explore') || 'null');
			if (s) f = { ...blank, ...s };
		} catch {}
		const p = new URLSearchParams(location.search);
		for (const k of ['layer', 'uc', 'kind', 'dialect'] as const) { const v = p.get(k); if (v) f[k] = v; }
	});
	$effect(() => {
		const snap = JSON.stringify(f);
		try { sessionStorage.setItem('explore', snap); } catch {}
	});

	const list = $derived.by(() => {
		let l = f.q ? search(f.q, 200) : entries.slice();
		l = l.filter(
			(e) =>
				(!f.kind || e.kind === f.kind) &&
				(!f.layer || e.layer === f.layer) &&
				(!f.variant || (e.variants ?? []).includes(f.variant)) &&
				(!f.uc || e.useCases.includes(f.uc)) &&
				(!f.dialect || e.dialects.includes(f.dialect)) &&
				(!f.access || e.access === f.access) &&
				(!f.cost || e.cost === f.cost) &&
				(!f.min || (e.scores?.overall ?? 0) >= f.min) &&
				(!f.open || isOpen(e)) &&
				(!f.tryable || hasTry(e)) &&
				(!f.hideFlag || !e.flags.some((x) => x.type === 'accuracy'))
		);
		if (!f.q || f.sort !== 'score') {
			if (f.sort === 'name') l.sort((a, b) => a.name.localeCompare(b.name));
			else if (f.sort === 'cost') l.sort((a, b) => (COST[a.cost]?.rank ?? 9) - (COST[b.cost]?.rank ?? 9) || (b.scores?.overall ?? 0) - (a.scores?.overall ?? 0));
			else l.sort((a, b) => (b.scores?.overall ?? -1) - (a.scores?.overall ?? -1));
		}
		return l;
	});
	const variantKeys = $derived([...new Set(entries.filter((e) => !f.layer || e.layer === f.layer).flatMap((e) => e.variants ?? []))]);
	const dialectKeys = ['msa', 'levantine', 'syrian', 'gulf', 'egyptian', 'maghrebi', 'iraqi', 'sudanese', 'arabizi', 'print', 'handwriting'];
</script>

<svelte:head><title>{i18n.t('exploreTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('exploreTitle')}</h1>
	<div class="layout">
		<aside class="card filters" aria-label="Filters">
			<label class="fl">{i18n.t('searchShort')}<input id="ex-q" type="search" bind:value={f.q} placeholder={i18n.t('searchShort')} /></label>
			<label class="fl">{i18n.t('kind')}
				<select id="ex-kind" bind:value={f.kind}><option value="">{i18n.t('any')}</option>{#each Object.entries(KINDS) as [k, v] (k)}<option value={k}>{i18n.p(v)}</option>{/each}</select>
			</label>
			<label class="fl">{i18n.t('layer')}
				<select id="ex-layer" bind:value={f.layer}><option value="">{i18n.t('allLayers')}</option>{#each Object.entries(LAYERS) as [k, v] (k)}<option value={k}>{i18n.p(v)}</option>{/each}</select>
			</label>
			{#if variantKeys.length}
				<label class="fl">{i18n.t('variant')}
					<select id="ex-variant" bind:value={f.variant}><option value="">{i18n.t('any')}</option>{#each variantKeys as k (k)}<option value={k}>{i18n.p(VARIANTS[k] ?? { en: k, ar: k })}</option>{/each}</select>
				</label>
			{/if}
			<label class="fl">{i18n.t('useCase')}
				<select id="ex-uc" bind:value={f.uc}><option value="">{i18n.t('any')}</option>{#each data.useCases as u (u.id)}<option value={u.id}>{i18n.p(u)}</option>{/each}</select>
			</label>
			<label class="fl">{i18n.t('dialect')}
				<select id="ex-dialect" bind:value={f.dialect}><option value="">{i18n.t('any')}</option>{#each dialectKeys as k (k)}<option value={k}>{i18n.p(DIALECT_FAMILIES[k])}</option>{/each}</select>
			</label>
			<label class="fl">{i18n.t('access')}
				<select id="ex-access" bind:value={f.access}><option value="">{i18n.t('any')}</option>{#each Object.entries(ACCESS) as [k, v] (k)}<option value={k}>{i18n.p(v)}</option>{/each}</select>
			</label>
			<label class="fl">{i18n.t('cost')}
				<select id="ex-cost" bind:value={f.cost}><option value="">{i18n.t('any')}</option>{#each Object.entries(COST) as [k, v] (k)}<option value={k}>{i18n.p(v)}</option>{/each}</select>
			</label>
			<label class="fl">{i18n.t('minScore')}: <b class="num">{f.min ? f.min.toFixed(1) : i18n.t('any')}</b>
				<input id="ex-min" type="range" min="0" max="4.5" step="0.25" bind:value={f.min} />
			</label>
			<label class="check"><input id="ex-open" type="checkbox" bind:checked={f.open} />{i18n.t('openOnly')}</label>
			<label class="check"><input id="ex-try" type="checkbox" bind:checked={f.tryable} />{i18n.t('tryOnly')}</label>
			<label class="check"><input id="ex-flag" type="checkbox" bind:checked={f.hideFlag} />{i18n.t('hideFlagged')}</label>
			<button class="btn small" onclick={() => (f = { ...blank })}>{i18n.t('clear')}</button>
		</aside>
		<section>
			<div class="row between bar">
				<p class="muted" aria-live="polite"><b class="num">{list.length}</b> {i18n.t('results')}</p>
				<label class="row small">{i18n.t('sort')}
					<select id="ex-sort" bind:value={f.sort}>
						<option value="score">{i18n.t('sortScore')}</option>
						<option value="cost">{i18n.t('sortCost')}</option>
						<option value="name">{i18n.t('sortName')}</option>
					</select>
				</label>
			</div>
			{#if list.length}
				<div class="grid">{#each list as e (e.id)}<EntryCard {e} />{/each}</div>
			{:else}
				<p class="muted">{i18n.t('notFound')}</p>
			{/if}
		</section>
	</div>
</div>

<style>
	.page { padding-top: 28px; }
	.layout { display: grid; grid-template-columns: 260px minmax(0, 1fr); gap: 24px; align-items: start; }
	.filters { display: grid; gap: 12px; position: sticky; top: 120px; max-height: calc(100vh - 140px); overflow: auto; }
	.fl { display: grid; gap: 4px; font-size: 13.5px; font-weight: 600; color: var(--muted); }
	.fl select, .fl input[type='search'] { width: 100%; }
	input[type='range'] { width: 100%; accent-color: var(--accent); min-height: 32px; }
	.bar { margin-bottom: 12px; }
	.bar p { margin: 0; }
	@media (max-width: 860px) {
		.layout { grid-template-columns: 1fr; }
		.filters { position: static; max-height: none; grid-template-columns: repeat(auto-fill, minmax(160px, 1fr)); }
	}
</style>
