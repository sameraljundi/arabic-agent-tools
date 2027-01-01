<script lang="ts">
	import { search, LAYERS, KINDS, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import { goto } from '$app/navigation';
	let { open = $bindable(false) }: { open?: boolean } = $props();
	let q = $state('');
	let sel = $state(0);
	let input: HTMLInputElement | undefined = $state();
	const res = $derived(search(q, 12));
	$effect(() => {
		if (open) setTimeout(() => input?.focus(), 10);
	});
	$effect(() => {
		q;
		sel = 0;
	});
	function go(id: string) {
		open = false;
		q = '';
		goto(resolve('/models/[id]', { id }));
	}
	function key(ev: KeyboardEvent) {
		if (ev.key === 'Escape') open = false;
		else if (ev.key === 'ArrowDown') { sel = Math.min(sel + 1, res.length - 1); ev.preventDefault(); }
		else if (ev.key === 'ArrowUp') { sel = Math.max(sel - 1, 0); ev.preventDefault(); }
		else if (ev.key === 'Enter' && res[sel]) go(res[sel].id);
	}
</script>

{#if open}
	<div class="ov" role="presentation" onclick={(e) => e.target === e.currentTarget && (open = false)}>
		<div class="pal card" role="dialog" aria-modal="true" aria-label={i18n.t('searchShort')}>
			<input bind:this={input} id="palette-q" type="search" bind:value={q} onkeydown={key} placeholder={i18n.t('searchPh')} autocomplete="off" />
			{#if q && !res.length}<p class="muted small pad">{i18n.t('notFound')}</p>{/if}
			<ul>
				{#each res as e, i (e.id)}
					<li>
						<button class:sel={i === sel} onclick={() => go(e.id)} onmouseenter={() => (sel = i)}>
							<span class="n">{e.name}</span>
							<span class="m">{i18n.p(KINDS[e.kind])} · {i18n.p(LAYERS[e.layer])}{e.scores ? ' · ' + fmt(e.scores.overall, i18n.lang) : ''}</span>
						</button>
					</li>
				{/each}
			</ul>
		</div>
	</div>
{/if}

<style>
	.ov { position: fixed; inset: 0; background: rgb(5 15 28 / 0.55); z-index: 50; display: grid; place-items: start center; padding: 10vh 14px 0; }
	.pal { width: min(640px, 100%); padding: 10px; box-shadow: 0 20px 60px rgb(0 0 0 / 0.35); }
	input { width: 100%; font-size: 17px; }
	ul { list-style: none; margin: 8px 0 0; padding: 0; max-height: 60vh; overflow: auto; }
	li button { width: 100%; text-align: start; display: grid; gap: 2px; padding: 10px 12px; border-radius: 8px; border: 0; background: transparent; color: var(--ink); cursor: pointer; font: inherit; }
	li button.sel { background: var(--sky-soft); }
	.n { font-weight: 600; }
	.m { font-size: 13px; color: var(--muted); }
	.pad { padding: 10px; margin: 0; }
</style>
