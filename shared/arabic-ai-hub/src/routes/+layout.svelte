<script lang="ts">
	import '../app.css';
	import favicon from '#lib/assets/favicon.svg';
	import Header from '#lib/components/Header.svelte';
	import SearchPalette from '#lib/components/SearchPalette.svelte';
	import { i18n } from '#lib/i18n.svelte';
	import { compare } from '#lib/compare.svelte';
	import { data } from '#lib/data';
	import { resolve } from '$app/paths';
	import { onMount } from 'svelte';
	let { children } = $props();
	let palette = $state(false);

	onMount(() => {
		i18n.load();
		compare.load();
		const hot = window.claude?.hot;
		hot?.snapshot(() => ({ lang: i18n.lang, compare: compare.ids }));
		hot?.ready((d: any) => {
			if (d?.lang) i18n.set(d.lang);
			if (Array.isArray(d?.compare)) compare.ids = d.compare;
		});
		const onKey = (e: KeyboardEvent) => {
			const t = e.target as HTMLElement;
			const typing = t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT');
			if ((e.key === '/' && !typing) || (e.key.toLowerCase() === 'k' && (e.metaKey || e.ctrlKey))) {
				e.preventDefault();
				palette = true;
			}
		};
		addEventListener('keydown', onKey);
		return () => removeEventListener('keydown', onKey);
	});
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

<Header onsearch={() => (palette = true)} />
<SearchPalette bind:open={palette} />
<main>{@render children()}</main>
<footer>
	<div class="wrap row between">
		<p class="small muted">{i18n.t('footerData')} {i18n.t('updated')}: {data.meta.updated}.</p>
		<nav class="row small">
			<a href={resolve('/about')}>{i18n.t('navAbout')}</a>
			<a href={resolve('/compare')}>{i18n.t('navCompare')}</a>
			<a href={resolve('/contribute')}>{i18n.t('navContribute')}</a>
		</nav>
	</div>
</footer>

<style>
	main { min-height: 70vh; }
	footer { border-top: 1px solid var(--line); padding: 22px 0; margin-top: 30px; }
	footer p { margin: 0; max-width: 70ch; }
	footer nav { gap: 16px; }
</style>
