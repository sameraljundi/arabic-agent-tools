<script lang="ts">
	import { byId, ACCESS, COST, LAYERS, DIALECT_FAMILIES, data, fmt, tier, hasTry } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { compare } from '#lib/compare.svelte';
	import { resolve } from '$app/paths';
	import Tier from '#lib/components/Tier.svelte';
	const list = $derived(compare.ids.map((id) => byId.get(id)).filter((e) => !!e));
	const dims = ['quality', 'dialects', 'openness', 'maturity'] as const;
</script>

<svelte:head><title>{i18n.t('compareTitle')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('compareTitle')}</h1>
	{#if !list.length}
		<p class="lead">{i18n.t('compareEmpty')}</p>
		<a class="btn primary" href={resolve('/explore')}>{i18n.t('navExplore')}</a>
	{:else}
		<div class="scroll">
			<table class="cmp">
				<thead>
					<tr><th class="name"></th>{#each list as e (e.id)}<th><a href={resolve('/models/[id]', { id: e.id })}>{e.name}</a><br /><button class="btn small" onclick={() => compare.toggle(e.id)}>{i18n.t('remove')}</button></th>{/each}</tr>
				</thead>
				<tbody>
					<tr><td class="name">{i18n.t('overall')}</td>{#each list as e (e.id)}<td><Tier score={e.scores?.overall} /></td>{/each}</tr>
					{#each dims as k (k)}
						<tr><td class="name">{i18n.t(k)}</td>{#each list as e (e.id)}{@const v = e.scores?.[k]}<td>{#if v != null}<div class="mini"><span class="bar"><i style="width:{(v / 5) * 100}%;background:var(--{tier(v)})"></i></span><b class="num">{fmt(v, i18n.lang)}</b></div>{:else}–{/if}</td>{/each}</tr>
					{/each}
					<tr><td class="name">{i18n.t('layer')}</td>{#each list as e (e.id)}<td>{i18n.p(LAYERS[e.layer])}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('builder')}</td>{#each list as e (e.id)}<td dir="auto">{e.builder}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('access')}</td>{#each list as e (e.id)}<td>{i18n.p(ACCESS[e.access])}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('licence')}</td>{#each list as e (e.id)}<td dir="auto">{e.licence}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('size')}</td>{#each list as e (e.id)}<td dir="auto">{e.size}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('cost')}</td>{#each list as e (e.id)}<td>{i18n.p(COST[e.cost])}{#if e.costNote}<br /><span class="small muted" dir="ltr">{e.costNote}</span>{/if}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('covers')}</td>{#each list as e (e.id)}<td>{e.dialects.map((x) => i18n.p(DIALECT_FAMILIES[x] ?? { en: x, ar: x })).join(', ')}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('usedFor')}</td>{#each list as e (e.id)}<td>{e.useCases.map((u) => i18n.p(data.useCases.find((x) => x.id === u))).join('; ')}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('warnAccuracy')}</td>{#each list as e (e.id)}<td class="warn">{e.flags.map((f) => i18n.p(f)).join(' ') || '–'}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('facts')}</td>{#each list as e (e.id)}<td dir="ltr" class="small">{e.facts}</td>{/each}</tr>
					<tr><td class="name">{i18n.t('tryIt')}</td>{#each list as e (e.id)}<td>{#if hasTry(e)}<a class="btn small primary" href={resolve('/models/[id]', { id: e.id })}>{i18n.t('tryIt')}</a>{:else}–{/if}</td>{/each}</tr>
				</tbody>
			</table>
		</div>
	{/if}
</div>

<style>
	.page { padding-top: 28px; }
	.cmp { min-width: 640px; }
	.cmp th { color: var(--ink); font-size: 15px; min-width: 200px; }
	.cmp th a { font-weight: 700; }
	.cmp th .btn { margin-top: 6px; }
	td.name { font-weight: 600; color: var(--muted); width: 150px; }
	.mini { display: grid; grid-template-columns: minmax(60px, 1fr) 2.4em; gap: 8px; align-items: center; }
	.warn { color: var(--needs); }
</style>
