<script lang="ts">
	import { data } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import GapCard from '#lib/components/GapCard.svelte';
	import Dialog from '#lib/components/Dialog.svelte';
	let join = $state(false);
	let propose = $state(false);
	let size = $state('');
	let starter = $state(false);
	const list = $derived(data.gaps.filter((g) => (!size || g.size === size) && (!starter || g.starter)));
	const sizes = [['Large', 'كبيرة'], ['Medium', 'متوسطة'], ['Small', 'صغيرة']];
	const order = (s: string) => ({ Large: 0, Medium: 1, Small: 2 })[s] ?? 3;
	const sorted = $derived([...list].sort((a, b) => order(a.size) - order(b.size)));
</script>

<svelte:head><title>{i18n.t('gapsTitle')} · {i18n.t('brand')}</title></svelte:head>

<section class="band">
	<div class="wrap hd">
		<h1>{i18n.t('gapsTitle')}</h1>
		<p class="l">{i18n.t('gapsLead')}</p>
		<div class="row">
			<button class="btn primary" onclick={() => (propose = true)}>{i18n.t('propose')}</button>
		</div>
	</div>
</section>

<div class="wrap page">
	<div class="row filt">
		<button class="btn small" class:on={!size} onclick={() => (size = '')}>{i18n.t('any')}</button>
		{#each sizes as s (s[0])}<button class="btn small" class:on={size === s[0]} onclick={() => (size = s[0])}>{i18n.lang === 'ar' ? 'فجوة ' + s[1] : s[0] + ' gaps'}</button>{/each}
		<label class="check"><input id="gap-starter" type="checkbox" bind:checked={starter} />{i18n.t('gapStarter')}</label>
	</div>
	<div class="grid wide">{#each sorted as g (g.id)}<GapCard {g} full onjoin={() => (join = true)} />{/each}</div>
	<p class="small muted note">{i18n.lang === 'ar' ? 'الجهد يفترض مهندس تعلم آلة متمرساً مع مراجعة محامٍ سوري حيث يلزم؛ تقديرات من الفهرس.' : 'Efforts assume one experienced ML engineer plus a Syrian lawyer for review where needed; estimates from the catalogue.'}</p>
</div>

<Dialog bind:open={join} />
<Dialog bind:open={propose} title={i18n.t('propose')} />

<style>
	.hd { padding: 32px 20px 28px; }
	.l { font-size: 18px; max-width: 75ch; }
	.page { padding-top: 22px; }
	.filt { margin-bottom: 16px; }
	.note { margin-top: 18px; }
</style>
