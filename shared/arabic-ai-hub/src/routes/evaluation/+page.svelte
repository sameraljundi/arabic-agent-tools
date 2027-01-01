<script lang="ts">
	import { data, fmt } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import Tier from '#lib/components/Tier.svelte';
	const indAr: Record<string, string> = { yes: 'نعم', no: 'لا', mostly: 'غالباً' };
	const indEn: Record<string, string> = { yes: 'Yes', no: 'No (builds models)', mostly: 'Mostly' };
</script>

<svelte:head><title>{i18n.t('navEval')} · {i18n.t('brand')}</title></svelte:head>

<div class="wrap page">
	<h1>{i18n.t('evalTitle')}</h1>
	<p class="lead">{i18n.t('evalLead')}</p>
	<table class="stack">
		<thead><tr><th>{i18n.lang === 'ar' ? 'الجهة أو اللوحة' : 'Organisation or leaderboard'}</th><th>{i18n.t('independent')}</th><th>{i18n.lang === 'ar' ? 'ما يقيسه' : 'What it measures'}</th><th>{i18n.t('facts')}</th><th>{i18n.t('overall')}</th></tr></thead>
		<tbody>
			{#each data.evaluators as ev (ev.name)}
				<tr>
					<td><a href={ev.url} target="_blank" rel="noopener noreferrer"><b>{ev.name}</b></a><br /><span class="small muted">{ev.op}</span></td>
					<td><span class="chip {ev.ind === 'yes' ? 'ready' : ev.ind === 'no' ? 'needs' : 'usable'}">{i18n.lang === 'ar' ? indAr[ev.ind] : indEn[ev.ind]}</span></td>
					<td dir="ltr" class="small">{ev.what}</td>
					<td dir="ltr" class="small">{ev.facts}</td>
					<td><Tier score={ev.overall} showLabel={false} /></td>
				</tr>
			{/each}
		</tbody>
	</table>
	<p class="callout">{i18n.lang === 'ar'
		? 'الفجوة العملية: لا توجد جهة مستقلة تدير لوحة عربية للوكلاء أو تصنيف سلامة أو لوحة لكلام اللهجات. أرخص تقييم مستقل: حمّل مجموعات الاختبار العربية في Inspect أو Moonshot وشغّلها بنفسك.'
		: 'The practical gap: no independent body runs an Arabic agent or tool-calling leaderboard, an Arabic safety grade, or a dialect speech leaderboard. The cheapest independent evaluation is to load Arabic test sets into Inspect or Moonshot and run them yourself.'}</p>

	<h2 class="sec">{i18n.t('safetyTitle')}</h2>
	<p class="lead">{i18n.t('safetyLead')}</p>
	<table class="stack">
		<thead><tr><th>{i18n.lang === 'ar' ? 'النموذج' : 'Model'}</th><th>{i18n.lang === 'ar' ? 'أدلة السلامة بالعربية' : 'Arabic safety evidence'}</th><th>{i18n.lang === 'ar' ? 'أين تذهب بياناتك' : 'Where your data goes'}</th><th>{i18n.t('safetyCol')}</th><th>{i18n.t('privacyCol')}</th><th>{i18n.t('overall')}</th></tr></thead>
		<tbody>
			{#each data.safety as s (s.model)}
				<tr>
					<td><b>{s.model}</b></td>
					<td dir="ltr" class="small">{s.evidence} <a href={s.src} target="_blank" rel="noopener noreferrer">↗</a></td>
					<td dir="ltr" class="small">{s.privacy}</td>
					<td><Tier score={s.safety} showLabel={false} /></td>
					<td><Tier score={s.priv} showLabel={false} /></td>
					<td><Tier score={s.overall} showLabel={false} /></td>
				</tr>
			{/each}
		</tbody>
	</table>
	<ul class="find">
		<li>{i18n.lang === 'ar' ? 'النماذج العربية حكام سلامة ضعفاء (أفضل دقة 48.3% في SalamahBench)، وGPT-4o كحكم التقط نحو 22% فقط من الإجابات غير الآمنة في ASAS، لذا تبقى المراجعة البشرية ضرورية.' : 'Native Arabic models are poor safety judges (best 48.3% accuracy in SalamahBench), and GPT-4o as a judge caught only about 22% of unsafe answers in ASAS, so human review stays necessary.'}</li>
		<li>{i18n.lang === 'ar' ? 'معيار AILuminate للسلامة من MLCommons بالإنجليزية فقط، والعربية ليست في خطته.' : "MLCommons' AILuminate safety benchmark is English-only, with no Arabic planned."}</li>
		<li>{i18n.lang === 'ar' ? 'مؤشر شفافية النماذج من ستانفورد (ديسمبر 2025) قيّم 13 مطوراً ليس بينهم أي جهة عربية.' : "Stanford's Foundation Model Transparency Index (Dec 2025) scored 13 developers, none of them Arab."}</li>
	</ul>
</div>

<style>
	.page { padding-top: 28px; }
	.sec { margin-top: 44px; }
	.callout { border-inline-start: 4px solid var(--accent); background: var(--bg2); padding: 12px 16px; border-radius: 8px; margin-top: 18px; }
	.find { display: grid; gap: 8px; margin-top: 16px; }
</style>
