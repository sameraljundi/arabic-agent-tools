<script lang="ts">
	import { entries, data, LAYERS, DIALECT_FAMILIES, ACCESS, COST, isOpen, fmt, tier, type Entry } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import { compare } from '#lib/compare.svelte';
	import { onMount } from 'svelte';
	import Tier from '#lib/components/Tier.svelte';

	const ucs = data.useCases.filter((u) => !['eval', 'training'].includes(u.id));
	let use = $state('rag');
	let self = $state(false);
	let free = $state(false);
	let dial = $state('');
	onMount(() => {
		const u = new URLSearchParams(location.search).get('use');
		if (u && ucs.some((x) => x.id === u)) use = u;
	});
	const uc = $derived(ucs.find((u) => u.id === use)!);
	const dialects = ['levantine', 'syrian', 'gulf', 'egyptian', 'maghrebi', 'iraqi'];

	function reasons(e: Entry) {
		const r: string[] = [];
		const ar = i18n.lang === 'ar';
		if (data.useCases.find((u) => u.id === use)?.best.includes(e.id)) r.push(ar ? 'من أفضل الأدوات لهذه الحالة في الفهرس' : 'Named a best tool for this use case in the catalogue');
		if (isOpen(e)) r.push(ar ? 'يمكن تشغيله على خوادمك' : 'Runs on your own servers');
		if (e.cost === 'free' || e.cost === 'selfhost-small') r.push(ar ? 'رخيص التشغيل' : 'Cheap to run');
		if (dial && e.dialects.includes(dial)) r.push((ar ? 'مُختبر على ' : 'Covers ') + i18n.p(DIALECT_FAMILIES[dial]));
		return r;
	}
	const picks = $derived.by(() => {
		return uc.layers.map((layer) => {
			let l = entries.filter((e) => e.layer === layer && e.useCases.includes(use) && e.kind !== 'dataset' && e.kind !== 'leaderboard' && e.kind !== 'benchmark');
			if (self) l = l.filter((e) => isOpen(e));
			if (free) l = l.filter((e) => e.cost !== 'api');
			const scoreOf = (e: Entry) => (e.scores?.overall ?? 2.5) + (dial && (e.dialects.includes(dial) || (dial === 'syrian' && e.dialects.includes('levantine'))) ? 0.5 : 0) + (uc.best.includes(e.id) ? 0.25 : 0);
			l.sort((a, b) => scoreOf(b) - scoreOf(a));
			return { layer, list: l.slice(0, 3) };
		});
	});
	const relGaps = $derived(data.gaps.filter((g) => uc.layers.includes(g.layer)).slice(0, 4));
</script>

<svelte:head><title>{i18n.t('chooseTitle')} · {i18n.t('brand')}</title></svelte:head>

<section class="band">
	<div class="wrap hd">
		<h1>{i18n.t('chooseTitle')}</h1>
		<p class="lead2">{i18n.t('chooseLead')}</p>
	</div>
</section>

<div class="wrap body">
	<form class="card qs" onsubmit={(e) => e.preventDefault()}>
		<fieldset>
			<legend>1. {i18n.t('q1')}</legend>
			<div class="opts">
				{#each ucs as u (u.id)}
					<label class="opt" class:on={use === u.id}><input type="radio" name="use" value={u.id} bind:group={use} />{i18n.p(u)}</label>
				{/each}
			</div>
		</fieldset>
		<fieldset>
			<legend>2. {i18n.t('q2')}</legend>
			<div class="opts">
				<label class="opt" class:on={self}><input type="radio" name="self" value={true} bind:group={self} />{i18n.t('yesSelf')}</label>
				<label class="opt" class:on={!self}><input type="radio" name="self" value={false} bind:group={self} />{i18n.t('noCloud')}</label>
			</div>
		</fieldset>
		<fieldset>
			<legend>3. {i18n.t('q3')}</legend>
			<div class="opts">
				<label class="opt" class:on={free}><input type="radio" name="free" value={true} bind:group={free} />{i18n.t('freeOnly')}</label>
				<label class="opt" class:on={!free}><input type="radio" name="free" value={false} bind:group={free} />{i18n.t('canPay')}</label>
			</div>
		</fieldset>
		<fieldset>
			<legend>4. {i18n.t('q4')}</legend>
			<div class="opts">
				<label class="opt" class:on={dial === ''}><input type="radio" name="dial" value="" bind:group={dial} />{i18n.t('anyDialect')}</label>
				{#each dialects as dk (dk)}<label class="opt" class:on={dial === dk}><input type="radio" name="dial" value={dk} bind:group={dial} />{i18n.p(DIALECT_FAMILIES[dk])}</label>{/each}
			</div>
		</fieldset>
	</form>

	<section class="out" aria-live="polite">
		<h2>{i18n.t('yourPicks')}: {i18n.p(uc)}</h2>
		<div class="sum card">
			{#if uc.readiness != null}<p><b>{i18n.t('readiness')}:</b> <Tier score={uc.readiness} /></p>{/if}
			<p><b>{i18n.t('weakest')}:</b> {i18n.lang === 'ar' ? uc.weakAr : uc.weakEn}</p>
		</div>
		{#each picks as p (p.layer)}
			<h3 class="lh">{i18n.p(LAYERS[p.layer])}</h3>
			{#if p.list.length}
				<ol class="picks">
					{#each p.list as e, i (e.id)}
						<li class="card pk">
							<div class="row between">
								<a class="pn" href={resolve('/models/[id]', { id: e.id })}>{i + 1}. {e.name}</a>
								<Tier score={e.scores?.overall} showLabel={false} />
							</div>
							<p class="small muted">{i18n.p(ACCESS[e.access])} · {i18n.p(COST[e.cost])}</p>
							<p class="small"><b>{i18n.t('why')}:</b> {reasons(e).join(' · ') || '—'}</p>
							{#each e.flags.filter((f) => f.type === 'accuracy') as f (f.en)}<p class="small warn">⚠ {i18n.p(f)}</p>{/each}
							<button class="btn small" class:on={compare.has(e.id)} onclick={() => compare.toggle(e.id)}>{compare.has(e.id) ? '✓ ' + i18n.t('inCompare') : '+ ' + i18n.t('addCompare')}</button>
						</li>
					{/each}
				</ol>
			{:else}
				<p class="muted">{i18n.t('noPick')}</p>
			{/if}
		{/each}
		{#if relGaps.length}
			<h3 class="lh">{i18n.t('navGaps')}</h3>
			<ul class="gl">{#each relGaps as g (g.id)}<li><a href={resolve('/gaps')}>{i18n.lang === 'ar' ? g.titleAr : g.titleEn}</a> <span class="muted small">· {i18n.lang === 'ar' ? g.effortAr : g.effortEn}</span></li>{/each}</ul>
		{/if}
	</section>
</div>

<style>
	.hd { padding: 30px 20px 26px; }
	.lead2 { font-size: 18px; margin: 0; }
	.body { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr); gap: 28px; padding-top: 24px; align-items: start; }
	.qs { display: grid; gap: 18px; position: sticky; top: 120px; }
	fieldset { border: 0; padding: 0; margin: 0; }
	legend { font: 600 17px var(--head); margin-bottom: 8px; }
	.opts { display: flex; flex-wrap: wrap; gap: 6px; }
	.opt { display: inline-flex; align-items: center; min-height: 40px; padding: 7px 12px; border: 1px solid var(--line); border-radius: 10px; cursor: pointer; font-size: 14px; }
	.opt input { position: absolute; opacity: 0; width: 1px; height: 1px; }
	.opt.on { background: var(--ink); color: var(--bg); border-color: var(--ink); }
	.opt:has(input:focus-visible) { outline: 3px solid var(--accent); outline-offset: 2px; }
	.sum p { margin: 0 0 6px; }
	.lh { margin-top: 20px; }
	.picks { list-style: none; padding: 0; margin: 0; display: grid; gap: 10px; }
	.pk p { margin: 4px 0; }
	.pn { font-weight: 700; font-size: 16px; }
	.warn { color: var(--needs); }
	.gl { padding-inline-start: 1.1em; }
	@media (max-width: 900px) { .body { grid-template-columns: 1fr; } .qs { position: static; } }
</style>
