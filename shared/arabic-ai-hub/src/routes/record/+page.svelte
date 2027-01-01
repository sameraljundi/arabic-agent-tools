<script lang="ts">
	import { data } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	const ar = $derived(i18n.lang === 'ar');
	let dialect = $state('');
	let town = $state('');
	let step = $state(0);
	let pressed = $state(false);
	const prompts = [
		['Tell us how you spent yesterday, the way you would tell a friend.', 'احكِ لنا كيف قضيت يوم أمس، كما تحكيه لصديق.'],
		['Describe how your family makes a dish you love.', 'صف كيف تحضّر عائلتك أكلة تحبها.'],
		['Give directions from your home to the nearest market.', 'دلّنا على الطريق من بيتك إلى أقرب سوق.'],
		['Ask a shopkeeper for three things and the price of each.', 'اطلب من صاحب دكان ثلاثة أشياء واسأله عن سعر كل واحد.'],
		['Read a number, a date and a phone number aloud.', 'اقرأ رقماً وتاريخاً ورقم هاتف بصوت عالٍ.']
	];
	const plan = data.syrianCollectionPlan;
	const varieties = data.syrianSubDialects;
	const chosen = $derived(varieties.find((d) => d.en === dialect));
</script>

<svelte:head><title>{ar ? 'سجّل صوتك' : 'Record your voice'} · {i18n.t('brand')}</title></svelte:head>

<div class="band"><div class="wrap hero">
	<h1>{ar ? 'سجّل صوتك بلهجتك' : 'Record your voice in your dialect'}</h1>
	<p class="lead">{ar ? 'لا يوجد نموذج يفهم الحمصي أو الفراتي أو الجزراوي لأن أحداً لم يسجّلها بعد. خمس دقائق من صوتك تساعد في بناء أول مجموعة بيانات مفتوحة للهجات السورية.' : 'No model understands Homsi, Furati or Jaziri because nobody has recorded them yet. Five minutes of your voice helps build the first open dataset of Syrian dialects.'}</p>
</div></div>

<div class="wrap page">
	<p class="note" role="note">{ar ? 'هذه نسخة تجريبية: لا تستخدم الميكروفون، ولا يُسجَّل أو يُرسل أي شيء.' : 'This is a preview: it doesn\'t use your microphone, and nothing is recorded or sent.'}</p>

	<div class="cols">
		<section class="card">
			<h2>{ar ? '1. من أين لهجتك؟' : '1. Where is your dialect from?'}</h2>
			<label>{ar ? 'اللهجة' : 'Dialect'}
				<select id="rec-dialect" bind:value={dialect}>
					<option value="">{ar ? 'اختر' : 'Choose'}</option>
					{#each varieties as d (d.en)}<option value={d.en}>{ar ? d.ar : d.en}</option>{/each}
					<option value="other">{ar ? 'لهجة أخرى' : 'Another dialect'}</option>
				</select>
			</label>
			{#if chosen}<p class="small muted">{ar ? chosen.where_ar : chosen.where_en}</p>{/if}
			<label>{ar ? 'المدينة أو القرية التي نشأت فيها' : 'Town or village where you grew up'}
				<input id="rec-town" type="text" bind:value={town} />
			</label>
			<p class="small muted">{ar ? 'نسأل عن مكان النشأة لا مكان السكن، لأن لهجتك تأتي من هناك.' : 'We ask where you grew up, not where you live now, because that is where your dialect comes from.'}</p>
		</section>

		<section class="card">
			<h2>{ar ? '2. أجب بلهجتك' : '2. Answer in your own dialect'}</h2>
			<p class="prompt">{ar ? prompts[step][1] : prompts[step][0]}</p>
			<div class="row">
				<button class="btn primary" type="button" onclick={() => (pressed = true)}>{ar ? 'سجّل (تجريبي)' : 'Record (preview)'}</button>
				<button class="btn" type="button" onclick={() => { step = (step + 1) % prompts.length; pressed = false; }}>{ar ? 'السؤال التالي' : 'Next prompt'}</button>
			</div>
			{#if pressed}<p class="ok" role="status">{ar ? 'لم يُسجَّل شيء: هذه نسخة تجريبية.' : 'Nothing was recorded: this is a preview.'}</p>{/if}
			<p class="small muted">{ar ? `السؤال ${step + 1} من ${prompts.length}` : `Prompt ${step + 1} of ${prompts.length}`}</p>
		</section>
	</div>

	<h2 class="sec" id="plan">{ar ? 'خطة جمع الأصوات وتنقيتها دون تعليق يدوي' : 'How voices get collected and cleaned without hand-labelling'}</h2>
	<p class="lead">{ar ? plan.summary_ar : plan.summary_en}</p>
	<ol class="flow">
		{#each plan.steps as f (f.title_en)}
			<li class="card"><b>{ar ? f.title_ar : f.title_en}</b><span class="small">{ar ? f.ar : f.en}</span></li>
		{/each}
	</ol>
	<p class="small muted">{ar ? plan.effort_ar : plan.effort_en}</p>
	<p class="small">{#each plan.sources as u, i (u)}<a href={u} target="_blank" rel="noopener noreferrer" style="margin-inline-end:8px">{ar ? 'مصدر' : 'Source'} {i + 1}</a>{/each}</p>
	<div class="row" style="margin-top:18px"><a class="btn" href={resolve('/dialects') + '#syria'}>{ar ? 'خريطة اللهجات السورية' : 'Syrian dialect map'}</a><a class="btn" href={resolve('/gaps')}>{i18n.t('navGaps')}</a></div>
</div>

<style>
	.hero { padding: 40px 0 34px; }
	.page { padding-top: 24px; padding-bottom: 40px; }
	.note { background: var(--sky-soft); border-radius: 8px; padding: 10px 12px; font-size: 14px; }
	.cols { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; margin-top: 16px; }
	.cols h2 { font-size: 1.1rem; margin-top: 0; }
	label { display: grid; gap: 6px; margin: 12px 0 4px; font-weight: 600; font-size: 14px; }
	select, input { font: inherit; padding: 9px 10px; border: 1px solid var(--line); border-radius: 8px; background: var(--bg); color: inherit; }
	.prompt { font-size: 1.15rem; font-weight: 600; min-height: 3.2em; }
	.ok { color: var(--ready); font-weight: 600; }
	.sec { margin-top: 40px; }
	.flow { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; counter-reset: s; }
	.flow li { display: grid; gap: 6px; counter-increment: s; }
	.flow li b::before { content: counter(s) '. '; color: var(--accent); }
</style>
