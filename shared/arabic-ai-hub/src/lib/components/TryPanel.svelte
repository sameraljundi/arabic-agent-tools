<script lang="ts">
	import type { Entry } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { notebook } from '#lib/notebook';
	import { asset } from '$app/paths';
	import CodeBlock from './CodeBlock.svelte';
	let { e }: { e: Entry } = $props();
	const q = $derived(e.quickstart);
	const nb = $derived(notebook(e));
	const nbText = $derived(nb ? JSON.stringify(nb, null, 1) : '');
	let tab = $state<'code' | 'serve' | 'nb'>('code');
	let done = $state(false);
	async function copyNb() {
		try { await navigator.clipboard.writeText(nbText); done = true; setTimeout(() => (done = false), 1600); } catch {}
	}
	const kindLabel: Record<string, [string, string]> = {
		model: ['Model card', 'بطاقة النموذج'], demo: ['Live demo', 'عرض مباشر'], colab: ['Colab', 'Colab'],
		api: ['API', 'واجهة برمجية'], docs: ['Docs', 'توثيق'], paper: ['Paper', 'ورقة بحثية'], page: ['Page', 'صفحة']
	};
</script>

<section class="try" id="try" aria-labelledby="try-h">
	<h2 id="try-h">{i18n.t('tryIt')}</h2>
	{#if q}
		<div class="tabs" role="tablist">
			<button role="tab" aria-selected={tab === 'code'} class:on={tab === 'code'} onclick={() => (tab = 'code')}>{i18n.t('quickstart')}</button>
			{#if q.serve}<button role="tab" aria-selected={tab === 'serve'} class:on={tab === 'serve'} onclick={() => (tab = 'serve')}>{i18n.t('serve')}</button>{/if}
			{#if nb}<button role="tab" aria-selected={tab === 'nb'} class:on={tab === 'nb'} onclick={() => (tab = 'nb')}>{i18n.t('notebook')}</button>{/if}
		</div>
		{#if q.note}<p class="note small">{q.note}</p>{/if}
		{#if tab === 'code'}
			{#if q.install}<CodeBlock code={q.install} label={i18n.t('install')} lang="bash" />{/if}
			<div style="height:10px"></div>
			<CodeBlock code={q.python} lang={q.lang ?? 'python'} />
		{:else if tab === 'serve' && q.serve}
			<CodeBlock code={q.serve} lang="bash + python" />
		{:else if tab === 'nb' && nb}
			<p class="small muted">{i18n.t('notebookNote')}</p>
			<div class="row">
				<button class="btn primary" onclick={copyNb}>{done ? i18n.t('copied') : i18n.t('copyNotebook')}</button>
				{#if !__PREVIEW__}<a class="btn" href={asset(`/notebooks/${e.id}.ipynb`)} download="{e.id}.ipynb">{i18n.t('downloadNotebook')}</a>{/if}
			</div>
		{/if}
	{:else}
		<p class="muted">{e.tryNote ?? i18n.t('noTry')}</p>
	{/if}
	{#if q && e.tryNote}<p class="small muted">{e.tryNote}</p>{/if}

	{#if e.links.length}
		<h3 class="lh">{i18n.t('links')}</h3>
		<ul class="links">
			{#each e.links as l (l.url)}
				<li>
					<a href={l.url} target="_blank" rel="noopener noreferrer">
						<span class="chip">{i18n.p(kindLabel[l.kind]?.[0] ?? l.kind, kindLabel[l.kind]?.[1])}</span>
						<span class="lb">{l.label}</span>
					</a>
					<span class="st small" title={l.status === 'verified' ? i18n.t('verified') : i18n.t('linked')}>{l.status === 'verified' ? '✓ ' + i18n.t('verified') : '↗ ' + i18n.t('linked')}</span>
				</li>
			{/each}
		</ul>
	{/if}
</section>

<style>
	.try { display: grid; gap: 10px; }
	.tabs { display: flex; gap: 4px; border-bottom: 1px solid var(--line); flex-wrap: wrap; }
	.tabs button { background: none; border: 0; border-bottom: 3px solid transparent; padding: 10px 12px; font: 600 14px var(--body); color: var(--muted); cursor: pointer; min-height: 44px; }
	.tabs button.on { color: var(--ink); border-color: var(--accent); }
	.note { background: var(--sky-soft); border-radius: 8px; padding: 8px 12px; margin: 0; }
	.lh { margin-top: 10px; }
	.links { list-style: none; padding: 0; margin: 0; display: grid; gap: 6px; }
	.links li { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px; align-items: center; padding: 8px 0; border-bottom: 1px solid var(--line); }
	.links a { display: inline-flex; gap: 8px; align-items: center; text-decoration: none; }
	.links a:hover .lb { text-decoration: underline; }
	.lb { font-weight: 600; }
	.st { color: var(--muted); }
</style>
