<script lang="ts">
	import { data, entries, stats, search, isValue, tier, fmt, LAYERS, byId } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import EntryCard from '#lib/components/EntryCard.svelte';
	import GapCard from '#lib/components/GapCard.svelte';
	import Dialog from '#lib/components/Dialog.svelte';

	let q = $state('');
	const res = $derived(search(q, 8));
	const values = entries
		.filter((e) => isValue(e) && e.kind !== 'dataset')
		.sort((a, b) => (b.scores?.overall ?? 0) - (a.scores?.overall ?? 0))
		.slice(0, 6);
	const starters = data.gaps.filter((g) => g.starter).slice(0, 3);
	const ucs = data.useCases.filter((u) => u.readiness != null);
	let join = $state(false);

	const findings: [string, string][] = [
		['Best Arabic reasoning still comes from big multilingual models: Qwen3.5 tops QIMMA (68.06), with Karnak (66.20) and Jais 2 (65.81) close behind.', 'أقوى فهم للعربية ما زال في النماذج الكبيرة متعددة اللغات: يتصدر Qwen3.5 لوحة QIMMA (68.06)، يليه كرنك (66.20) وجيس 2 (65.81).'],
		['Tool calling is the weak link: accuracy drops 5 to 10% on average with Arabic prompts. Keep tool schemas in English.', 'استدعاء الأدوات هو الحلقة الأضعف: تنخفض الدقة 5 إلى 10% في المتوسط مع الطلبات العربية. أبقِ تعريفات الأدوات بالإنجليزية.'],
		['No speech system covers all dialects: Syrian is 38% word error at best, Egyptian 44%, Algerian 51%.', 'لا يوجد نظام كلام يغطي كل اللهجات: أفضل نسبة خطأ في السورية 38%، والمصرية 44%، والجزائرية 51%.'],
		['Dialect data exists but is mostly research-only; MASC (1,000 hours, CC BY 4.0) is the largest openly licensed speech set.', 'بيانات اللهجات موجودة لكنها غالباً للبحث فقط؛ MASC (1000 ساعة، CC BY 4.0) أكبر مجموعة كلام مفتوحة الترخيص.'],
		['Most Arabic leaderboards are run by model builders; Stanford HELM and Artificial Analysis are the main independent ones.', 'معظم لوحات الترتيب العربية تديرها جهات تبني نماذج؛ أبرز الجهات المستقلة HELM من ستانفورد وArtificial Analysis.'],
		['The full agent pipeline is mostly language-neutral; Arabic is weakest at security (2.0), monitoring (2.5), guardrails and voice (2.75).', 'مسار الوكيل الكامل محايد لغوياً في معظمه؛ وأضعف الطبقات للعربية الأمن (2.0) والمراقبة (2.5) والحواجز والصوت (2.75).'],
		['Hybrid text RAG is ready (4.0), but visual document RAG and graph RAG score 2.0.', 'الاسترجاع النصي الهجين جاهز (4.0)، لكن الاسترجاع البصري والمعرفي عند 2.0.'],
		['Singapore shows the recipe: one S$70M programme produced an open model with tool calling, a speech model at about 5% error, a native benchmark and a government guard model.', 'سنغافورة تقدّم الوصفة: برنامج واحد بـ70 مليون دولار سنغافوري أنتج نموذجاً مفتوحاً يدعم استدعاء الأدوات، ونموذج كلام بخطأ نحو 5%، ومعياراً محلياً، ومرشح أمان حكومياً.']
	];
</script>

<svelte:head><title>{i18n.t('brand')}</title></svelte:head>

<section class="band hero">
	<div class="wrap hgrid">
		<div class="copy">
			<h1>{i18n.t('heroTitle')}</h1>
			<p class="hl">{i18n.t('heroLead')}</p>
			<div class="sbox">
				<label class="sr" for="home-q">{i18n.t('searchShort')}</label>
				<input id="home-q" type="search" bind:value={q} placeholder={i18n.t('searchPh')} autocomplete="off" />
				{#if q}
					<ul class="hres card">
						{#each res as e (e.id)}
							<li><a href={resolve('/models/[id]', { id: e.id })}><b>{e.name}</b><span>{i18n.p(LAYERS[e.layer])}{e.scores ? ' · ' + fmt(e.scores.overall, i18n.lang) : ''}</span></a></li>
						{:else}
							<li class="muted small" style="padding:10px">{i18n.t('notFound')}</li>
						{/each}
					</ul>
				{/if}
			</div>
			<div class="row quick">
				<a class="btn primary" href={resolve('/choose')}>{i18n.t('navChoose')}</a>
				<a class="btn" href={resolve('/pipeline')}>{i18n.t('navPipeline')}</a>
				<a class="btn" href={resolve('/gaps')}>{i18n.t('navGaps')}</a>
			</div>
		</div>
		<div class="figs" aria-label="Catalogue size">
			<div><b class="num">{stats.entries}</b><span>{i18n.t('statEntries')}</span></div>
			<div><b class="num">{stats.tryable}</b><span>{i18n.t('statTry')}</span></div>
			<div><b class="num">{stats.gaps}</b><span>{i18n.t('statGaps')}</span></div>
			<div><b class="num">{stats.dialects}</b><span>{i18n.t('statDialects')}</span></div>
		</div>
	</div>
</section>

<section class="section">
	<div class="wrap">
		<div class="row between"><h2>{i18n.t('homeUseCases')}</h2><a href={resolve('/use-cases')}>{i18n.t('seeAll')}</a></div>
		<p class="muted">{i18n.t('homeUseCasesLead')}</p>
		<div class="ucs">
			{#each ucs as u (u.id)}
				<a class="uc" href={resolve('/choose') + (__PREVIEW__ ? '' : '?use=' + u.id)}>
					<span class="ut">{i18n.p(u)}</span>
					<span class="bar"><i style="width:{((u.readiness ?? 0) / 5) * 100}%;background:var(--{tier(u.readiness)})"></i></span>
					<span class="num rv">{fmt(u.readiness, i18n.lang)}</span>
					<span class="w small muted">{i18n.lang === 'ar' ? u.weakAr : u.weakEn}</span>
				</a>
			{/each}
		</div>
	</div>
</section>

<section class="section alt">
	<div class="wrap">
		<h2>{i18n.t('homeFindings')}</h2>
		<ol class="finds">
			{#each findings as f, i (i)}<li>{i18n.lang === 'ar' ? f[1] : f[0]}</li>{/each}
		</ol>
	</div>
</section>

<section class="section">
	<div class="wrap">
		<div class="row between"><h2>{i18n.t('homeValue')}</h2><a href={resolve('/explore')}>{i18n.t('seeAll')}</a></div>
		<p class="muted">{i18n.t('homeValueLead')}</p>
		<div class="grid">{#each values as e (e.id)}<EntryCard {e} />{/each}</div>
	</div>
</section>

<section class="section alt">
	<div class="wrap">
		<div class="row between"><h2>{i18n.t('homeGaps')}</h2><a href={resolve('/gaps')}>{i18n.t('seeAll')}</a></div>
		<p class="muted">{i18n.t('homeGapsLead')}</p>
		<div class="grid wide">{#each starters as g (g.id)}<GapCard {g} onjoin={() => (join = true)} />{/each}</div>
	</div>
</section>

<section class="section">
	<div class="wrap two">
		<div>
			<h2>{i18n.t('relatedLangsTitle')}</h2>
			<p class="muted">{i18n.t('relatedLangsLead')}</p>
			<div class="row">
				{#each Object.entries(data.relatedLanguages) as [code, l] (code)}<span class="chip">{i18n.p(l)}</span>{/each}
			</div>
			<p style="margin-top:12px"><a href={resolve('/contribute') + (__PREVIEW__ ? '' : '#related')}>{i18n.t('seeAll')}</a></p>
		</div>
		<div>
			<h2>{i18n.t('navSovereign')}</h2>
			<p class="muted">{i18n.t('sovLead')}</p>
			<a class="btn" href={resolve('/sovereign')}>{i18n.t('sgTitle')}</a>
		</div>
	</div>
</section>

<Dialog bind:open={join} />

<style>
	.hero { padding: 48px 0 40px; }
	.hgrid { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: 32px; align-items: center; }
	.hl { font-size: 18px; max-width: 60ch; }
	.sbox { position: relative; margin: 18px 0 14px; }
	.sbox input { width: 100%; min-height: 56px; font-size: 17px; border: 0; box-shadow: 0 6px 24px rgb(16 34 58 / 0.18); }
	.hres { position: absolute; inset-inline: 0; top: calc(100% + 6px); z-index: 5; list-style: none; margin: 0; padding: 6px; color: var(--ink); }
	.hres a { display: grid; padding: 9px 10px; border-radius: 8px; text-decoration: none; }
	.hres a:hover, .hres a:focus { background: var(--sky-soft); }
	.hres span { font-size: 13px; color: var(--muted); }
	.quick .btn:not(.primary) { background: transparent; border-color: currentColor; color: inherit; }
	.figs { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
	.figs div { background: rgb(255 255 255 / 0.18); border-radius: 14px; padding: 18px; display: grid; }
	.figs b { font: 600 clamp(34px, 5vw, 48px)/1 var(--head); }
	.figs span { font-size: 14px; margin-top: 6px; }
	.ucs { display: grid; gap: 4px; margin-top: 10px; }
	.uc { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(80px, 1fr) 3em minmax(0, 1.6fr); gap: 14px; align-items: center; padding: 12px 8px; border-bottom: 1px solid var(--line); text-decoration: none; border-radius: 8px; }
	.uc:hover { background: var(--bg2); }
	.ut { font-weight: 600; }
	.rv { font-weight: 700; }
	.finds { display: grid; gap: 10px; padding-inline-start: 1.3em; max-width: 90ch; font-size: 16.5px; }
	.two { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
	@media (max-width: 860px) {
		.hgrid, .two { grid-template-columns: 1fr; }
		.uc { grid-template-columns: minmax(0, 1fr) 3em; }
		.uc .bar { grid-column: 1 / -1; grid-row: 2; }
		.uc .w { grid-column: 1 / -1; }
	}
</style>
