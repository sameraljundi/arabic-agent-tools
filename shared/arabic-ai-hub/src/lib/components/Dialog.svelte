<script lang="ts">
	import { i18n } from '#lib/i18n.svelte';
	let { open = $bindable(false), title = '' }: { open?: boolean; title?: string } = $props();
	let fields = $state({ name: '', idea: '' });
	let sent = $state(false);
	function submit(e: SubmitEvent) {
		e.preventDefault();
		sent = true;
	}
	$effect(() => {
		if (!open) { sent = false; fields = { name: '', idea: '' }; }
	});
</script>

{#if open}
	<div class="ov" role="presentation" onclick={(e) => e.target === e.currentTarget && (open = false)} onkeydown={(e) => e.key === 'Escape' && (open = false)}>
		<div class="dlg card" role="dialog" aria-modal="true" aria-labelledby="dlg-t">
			<h3 id="dlg-t">{title || i18n.t('mockTitle')}</h3>
			<p class="note">{i18n.t('mockBody')}</p>
			<form onsubmit={submit}>
				<label>{i18n.lang === 'ar' ? 'ما الذي تريد بناءه أو تحسينه؟' : 'What would you build or improve?'}
					<textarea id="mock-idea" rows="3" bind:value={fields.idea}></textarea>
				</label>
				<label>{i18n.lang === 'ar' ? 'مهاراتك (اختياري)' : 'Your skills (optional)'}
					<input id="mock-skills" type="text" bind:value={fields.name} />
				</label>
				{#if sent}<p class="ok" role="status">{i18n.lang === 'ar' ? 'لم يُرسل شيء: هذه نسخة تجريبية.' : 'Nothing was sent: this is a preview.'}</p>{/if}
				<div class="row">
					<button class="btn primary" type="submit">{i18n.lang === 'ar' ? 'جرّب الإرسال (تجريبي)' : 'Try submitting (preview)'}</button>
					<button class="btn" type="button" onclick={() => (open = false)}>{i18n.t('close')}</button>
				</div>
			</form>
		</div>
	</div>
{/if}

<style>
	.ov { position: fixed; inset: 0; background: rgb(5 15 28 / 0.55); z-index: 50; display: grid; place-items: center; padding: 14px; }
	.dlg { width: min(520px, 100%); }
	.note { background: var(--sky-soft); border-radius: 8px; padding: 10px 12px; font-size: 14px; }
	form { display: grid; gap: 12px; }
	label { display: grid; gap: 6px; font-size: 14px; font-weight: 600; }
	.ok { color: var(--ready); font-weight: 600; margin: 0; }
</style>
