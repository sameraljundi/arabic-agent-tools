<script lang="ts">
	import { byId, data } from '#lib/data';
	import { i18n } from '#lib/i18n.svelte';
	import { resolve } from '$app/paths';
	import Dialog from '#lib/components/Dialog.svelte';
	import Tier from '#lib/components/Tier.svelte';
	let open = $state(false);
	const ar = $derived(i18n.lang === 'ar');
	const near = ['receiptsense', 'gemini-ocr', 'invizo', 'qari-ocr', 'baseer-nakba', 'online-khatt'].map((id) => byId.get(id)!).filter(Boolean);
	const steps: [string, string, string, string][] = [
		['Define the fields', 'عرّف الحقول', 'Restaurant name, date, invoice number, each item (name, quantity, unit price, line total), service charge or tax, total, currency (Syrian pound or dollars), and free handwritten notes.', 'اسم المطعم، التاريخ، رقم الفاتورة، كل صنف (الاسم، الكمية، سعر الوحدة، المجموع)، رسوم الخدمة أو الضريبة، الإجمالي، العملة (ليرة سورية أو دولار)، والملاحظات المكتوبة يدوياً.'],
		['Collect invoices', 'اجمع الفواتير', 'A simple upload channel (web page, or a Telegram or WhatsApp bot) where restaurants photograph invoices, with consent, a small payment per invoice and automatic removal of personal data before storage. Aim for 500 to start and 2,000 to 5,000 for a robust model.', 'قناة رفع بسيطة (صفحة ويب أو بوت تيليغرام أو واتساب) يصوّر فيها المطاعم الفواتير، بموافقتهم ومقابل صغير لكل فاتورة وحذف آلي للبيانات الشخصية قبل الحفظ. ابدأ بـ500 واهدف إلى 2,000 إلى 5,000.'],
		['Pre-label, then correct', 'وسّم مسبقاً ثم صحّح', 'Run Gemini or GPT-4o to produce the fields as JSON, then have people correct them in Label Studio (Apache 2.0, self-hosted). Use the image templates for photos.', 'شغّل Gemini أو GPT-4o لإخراج الحقول بصيغة JSON، ثم صحّحها في Label Studio (مفتوح ذاتي الاستضافة). استخدم قوالب الصور.'],
		['Add cheap extra data', 'أضف بيانات إضافية رخيصة', 'Pre-train on ReceiptSense for printed receipts, and generate synthetic invoices by rendering real Syrian menu items and prices in handwriting-style fonts.', 'درّب مسبقاً على ReceiptSense للإيصالات المطبوعة، وولّد فواتير اصطناعية بأصناف وأسعار سورية حقيقية بخطوط تشبه خط اليد.'],
		['Fine-tune one model end to end', 'اضبط نموذجاً واحداً من البداية للنهاية', 'LoRA-tune an open vision model (Qwen2.5-VL 3B or 7B, the base of QARI and Baseer) to read the photo and output the JSON directly.', 'اضبط نموذج رؤية مفتوحاً (Qwen2.5-VL بحجم 3 أو 7 مليارات) ليقرأ الصورة ويخرج JSON مباشرة.'],
		['Check the maths automatically', 'تحقق من الحساب آلياً', 'Quantity times unit price must equal each line total, and lines must add up to the total; any mismatch goes to a person.', 'الكمية × سعر الوحدة = مجموع السطر، ومجموع الأسطر = الإجمالي؛ أي اختلاف يُحال إلى شخص.'],
		['Measure and keep learning', 'قِس واستمر في التعلم', 'Hold back 200 invoices as a test set; track field accuracy, exact match on the total and character error; feed every correction back into weekly retraining.', 'احتفظ بـ200 فاتورة للاختبار؛ تابع دقة الحقول ومطابقة الإجمالي ونسبة خطأ الأحرف؛ وأعد كل تصحيح إلى تدريب أسبوعي.']
	];
	const check = `def check_invoice(inv: dict, tol: float = 0.01) -> list[str]:
    """Return problems found; an empty list means the maths adds up."""
    problems = []
    total = 0.0
    for i, item in enumerate(inv["items"], 1):
        line = item["quantity"] * item["unit_price"]
        if abs(line - item["line_total"]) > tol * max(1, line):
            problems.append(f"line {i}: {item['quantity']} x {item['unit_price']} != {item['line_total']}")
        total += item["line_total"]
    total += inv.get("service_charge", 0) + inv.get("tax", 0)
    if abs(total - inv["total"]) > tol * max(1, total):
        problems.append(f"total: lines add to {total}, invoice says {inv['total']}")
    return problems`;
	import CodeBlock from '#lib/components/CodeBlock.svelte';
</script>

<svelte:head><title>{i18n.t('guideInvoice')} · {i18n.t('brand')}</title></svelte:head>

<section class="band"><div class="wrap hd">
	<h1>{i18n.t('guideInvoice')}</h1>
	<p class="l">{ar ? 'لا يوجد نموذج مدرب لفواتير المطاعم العربية المكتوبة يدوياً. يمكن بناء نموذج صالح في 6 إلى 10 أسابيع بجمع بضعة آلاف من الفواتير ووسمها مسبقاً بنموذج رؤية وضبط نموذج مفتوح.' : 'No trained model exists for handwritten Arabic restaurant invoices. A usable one can be built in roughly 6 to 10 weeks by collecting a few thousand real invoices, pre-labelling them with a vision model and fine-tuning an open one.'}</p>
	<button class="btn primary" onclick={() => (open = true)}>{i18n.t('join')}</button>
</div></section>

<div class="wrap page">
	<h2>{ar ? 'أقرب النماذج والبيانات الموجودة' : 'Nearest existing models and data'}</h2>
	<div class="grid">
		{#each near as e (e.id)}
			<a class="card nm" href={resolve('/models/[id]', { id: e.id })}>
				<div class="row between"><b>{e.name}</b><Tier score={e.scores?.overall} showLabel={false} /></div>
				<span class="small muted">{ar ? e.summaryAr : e.summary}</span>
			</a>
		{/each}
	</div>
	<h2 class="sec">{ar ? 'كيف تبنيه: سبع خطوات' : 'How to build it: seven steps'}</h2>
	<ol class="steps">{#each steps as s, i (i)}<li><b>{ar ? s[1] : s[0]}.</b> {ar ? s[3] : s[2]}</li>{/each}</ol>
	<h3>{ar ? 'فحص الحساب الآلي' : 'Automatic maths check'}</h3>
	<CodeBlock code={check} />
	<h2 class="sec">{ar ? 'الجهد التقريبي' : 'Rough effort'}</h2>
	<p>{ar ? 'أسبوع إلى أسبوعين لقناة الرفع والوسم؛ نحو 100 إلى 170 ساعة وسم لتصحيح 2,000 فاتورة (3 إلى 5 دقائق لكل منها)؛ 2 إلى 3 أسابيع للضبط والتقييم على معالج رسوميات بذاكرة 24 إلى 80 غيغابايت. المجموع 6 إلى 10 أسابيع مع مهندس واحد وموسِّمَين أو ثلاثة بدوام جزئي.' : '1 to 2 weeks for the upload channel and labelling setup; about 100 to 170 labeller-hours to correct 2,000 pre-labelled invoices at 3 to 5 minutes each; 2 to 3 weeks of fine-tuning and evaluation on one 24 to 80 GB GPU. Total about 6 to 10 weeks with one ML engineer and two or three part-time labellers.'}</p>
	<p class="muted">{ar ? 'الخطوات نفسها تصلح لأي نموذج متخصص: أحكام المحاكم، الوصفات الطبية، سندات الملكية، النماذج الحكومية.' : 'The same seven steps work for any task-specific model: court rulings, pharmacy prescriptions, property deeds or government forms.'}</p>
</div>

<Dialog bind:open title={i18n.t('guideInvoice')} />

<style>
	.hd { padding: 32px 20px 28px; }
	.l { font-size: 18px; max-width: 75ch; }
	.page { padding-top: 26px; }
	.sec { margin-top: 36px; }
	.nm { text-decoration: none; display: grid; gap: 6px; }
	.nm:hover { border-color: var(--ink); }
	.steps { display: grid; gap: 10px; max-width: 90ch; }
</style>
