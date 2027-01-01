<script lang="ts">
	import { tier, TIER_LABEL, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	let { score, showLabel = true }: { score: number | null | undefined; showLabel?: boolean } = $props();
	const tr = $derived(tier(score));
</script>

<span class="chip {tr}" title={i18n.p(TIER_LABEL[tr])}>
	{#if score != null}<b class="num">{fmt(score, i18n.lang)}</b>{/if}
	{#if showLabel || score == null}<span>{i18n.p(TIER_LABEL[tr])}</span>{/if}
</span>
