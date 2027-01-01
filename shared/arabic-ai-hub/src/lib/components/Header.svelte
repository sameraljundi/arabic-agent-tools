<script lang="ts">
	import { i18n } from '#lib/i18n.svelte';
	import { compare } from '#lib/compare.svelte';
	import { resolve } from '$app/paths';
	import { page } from '$app/state';
	let { onsearch }: { onsearch: () => void } = $props();
	let open = $state(false);
	const nav = $derived([
		{ href: resolve('/explore'), k: 'navExplore' as const, id: '/explore' },
		{ href: resolve('/pipeline'), k: 'navPipeline' as const, id: '/pipeline' },
		{ href: resolve('/choose'), k: 'navChoose' as const, id: '/choose' },
		{ href: resolve('/use-cases'), k: 'navUseCases' as const, id: '/use-cases' },
		{ href: resolve('/gaps'), k: 'navGaps' as const, id: '/gaps' },
		{ href: resolve('/datasets'), k: 'navDatasets' as const, id: '/datasets' },
		{ href: resolve('/dialects'), k: 'navDialects' as const, id: '/dialects' },
		{ href: resolve('/evaluation'), k: 'navEval' as const, id: '/evaluation' },
		{ href: resolve('/sovereign'), k: 'navSovereign' as const, id: '/sovereign' },
		{ href: resolve('/contribute'), k: 'navContribute' as const, id: '/contribute' }
	]);
</script>

<header>
	{#if __PREVIEW__}<div class="pv">{i18n.t('previewBanner')}</div>{/if}
	<div class="wrap bar">
		<a class="brand" href={resolve('/')}>
			<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#10223a"/><path d="M8 21c3 2 9 2 12-1s3-8 0-10" stroke="#4fb3e8" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="22" cy="23" r="2.6" fill="#ff7a1a"/></svg>
			<span>{i18n.t('brand')}</span>
		</a>
		<button class="btn sbtn" onclick={onsearch} aria-label={i18n.t('searchShort')}>
			<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2" fill="none"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2"/></svg>
			<span class="hide-s">{i18n.t('searchShort')}</span><kbd class="hide-s">/</kbd>
		</button>
		<a class="btn cmp" href={resolve('/compare')}>{i18n.t('navCompare')} <b class="num">{compare.ids.length}</b></a>
		<button class="btn lang" onclick={() => i18n.toggle()} lang={i18n.lang === 'ar' ? 'en' : 'ar'}>{i18n.t('langSwitch')}</button>
		<button class="btn menu" aria-expanded={open} aria-controls="mainnav" onclick={() => (open = !open)} aria-label="Menu">☰</button>
	</div>
	<nav id="mainnav" class="wrap" class:open aria-label="Main">
		{#each nav as n (n.k)}
			<a href={n.href} aria-current={page.route.id?.startsWith(n.id) ? 'page' : undefined} onclick={() => (open = false)}>{i18n.t(n.k)}</a>
		{/each}
	</nav>
</header>

<style>
	header { position: sticky; top: 0; z-index: 20; background: var(--bg); border-bottom: 1px solid var(--line); }
	.pv { background: var(--accent); color: #1b0d00; text-align: center; font-size: 13px; font-weight: 600; padding: 3px; }
	.bar { display: flex; align-items: center; gap: 10px; min-height: 60px; }
	.brand { display: flex; align-items: center; gap: 10px; font: 700 19px var(--head); text-decoration: none; margin-inline-end: auto; }
	.sbtn { color: var(--muted); min-width: 44px; }
	kbd { border: 1px solid var(--line); border-radius: 5px; padding: 0 6px; font-size: 12px; }
	.cmp b { background: var(--bg2); border-radius: 99px; padding: 0 7px; }
	.menu { display: none; font-size: 18px; min-width: 44px; justify-content: center; }
	nav { display: flex; gap: 4px; overflow-x: auto; padding-bottom: 8px; }
	nav a { padding: 7px 11px; border-radius: 8px; text-decoration: none; font-size: 14.5px; font-weight: 500; color: var(--muted); white-space: nowrap; }
	nav a:hover { color: var(--ink); background: var(--bg2); }
	nav a[aria-current='page'] { color: var(--ink); background: var(--sky-soft); }
	@media (max-width: 760px) {
		.hide-s { display: none; }
		.brand span { font-size: 16px; }
		.menu { display: inline-flex; }
		.cmp { display: none; }
		nav { display: none; flex-direction: column; }
		nav.open { display: flex; }
		nav a { padding: 11px; }
	}
</style>
