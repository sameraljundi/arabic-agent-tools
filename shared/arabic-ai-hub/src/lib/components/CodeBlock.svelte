<script lang="ts">
	import { i18n } from '#lib/i18n.svelte';
	let { code, label = '', lang = 'python' }: { code: string; label?: string; lang?: string } = $props();
	let done = $state(false);
	async function copy() {
		try {
			await navigator.clipboard.writeText(code);
			done = true;
			setTimeout(() => (done = false), 1600);
		} catch {
			done = false;
		}
	}
</script>

<div class="cb" dir="ltr">
	<div class="top">
		<span>{label || lang}</span>
		<button class="btn small" onclick={copy} aria-live="polite">{done ? i18n.t('copied') : i18n.t('copy')}</button>
	</div>
	<pre><code>{code}</code></pre>
</div>

<style>
	.cb { background: var(--code); color: #e3eefa; border-radius: 10px; overflow: hidden; }
	.top { display: flex; justify-content: space-between; align-items: center; padding: 6px 8px 6px 14px; font-size: 12.5px; color: #9fb6cc; border-bottom: 1px solid #22364d; }
	.top .btn { background: #1c3047; color: #e3eefa; border-color: #2c4663; }
	pre { padding: 14px; font-size: 13px; line-height: 1.55; }
	code { overflow-wrap: normal; white-space: pre; }
</style>
