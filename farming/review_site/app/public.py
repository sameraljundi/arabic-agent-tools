"""Open pages: anyone can read the Q&A, crop cards and the datasets catalogue, confirm what is right
with one tap, or send a short correction, comment or new dataset. Nothing a visitor sends is shown
publicly until a signed-in reviewer accepts it (see feedback.py for the rule)."""
import json
import math

from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from itsdangerous import BadSignature, SignatureExpired, TimestampSigner
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import cards as cc
from . import catalogue as cat
from . import feedback as fbk
from . import items as it
from . import status as st
from .auth import check_csrf
from .db import get_db
from .items import _safe_url, _text
from .models import CatalogueItem, CropCard, Entry, Feedback, Reviewer

PAGES = {
    "remote-sensing": {"title": "دليل الخرائط من صور الأقمار الصناعية", "file": "../landscape/remote_sensing_guide.md",
                       "blurb": "كيف نرسم الحقول ونرصد الأشجار المفقودة في سوريا ببيانات مجانية (بالإنجليزية)."},
    "image-bank": {"title": "بنك صور الزراعة السورية", "file": "../images/README.md",
                   "blurb": "صور مفتوحة الترخيص من سوريا والجولان السوري والدول المجاورة للتدريب وللمراجعين (بالإنجليزية)."},
    "images-datasets": {"title": "مجموعات الصور التي فحصناها", "file": "../images/datasets_checked.md",
                        "blurb": "كل مكتبة صور نظرنا فيها، مع التغطية والترخيص والجودة (بالإنجليزية)."},
}
GITHUB_RAW = "https://raw.githubusercontent.com/sameraljundi/arabic-agent-tools/main/farming/"
_file_cache: dict[str, str] = {}


def project_file(rel: str) -> str:
    """Read a project file from the repo checkout (review_site/../...), or once from GitHub."""
    from pathlib import Path
    if rel in _file_cache:
        return _file_cache[rel]
    base = Path(__file__).resolve().parent.parent
    path = (base / rel).resolve()
    text = ""
    if path.exists() and str(path).startswith(str(base.parent)):
        text = path.read_text(encoding="utf-8-sig")
    elif rel.startswith("../"):
        try:
            import urllib.request
            with urllib.request.urlopen(GITHUB_RAW + rel[3:], timeout=15) as resp:  # noqa: S310 (fixed https host)
                text = resp.read().decode("utf-8-sig")
        except Exception as exc:
            print(f"project_file: could not fetch {rel}: {exc}", flush=True)
            return ""
    _file_cache[rel] = text
    return text


PAGE_SIZE = 20
MIN_SECONDS = 2  # a person can't fill a form faster than this

PUBLIC_STATUS = {
    "unreviewed": ("لم يراجعه مختص بعد", "pending"),
    "needs_second": ("راجعه مختص واحد، وينتظر مختصاً ثانياً", "partial"),
    "approved": ("راجعه واعتمده مختصون", "ok"),
    "needs_edit": ("مختص طلب تعديله، قيد التصحيح", "warn"),
    "rejected": ("رفضه مختص، لا تعتمد عليه", "bad"),
}


def client_key(request: Request) -> str:
    for h in ("cf-connecting-ip", "true-client-ip"):
        v = request.headers.get(h, "").strip()
        if v:
            return v[:64]
    xff = request.headers.get("x-forwarded-for", "")
    if xff:
        return xff.split(",")[-1].strip()[:64]
    return request.client.host if request.client else "unknown"


def optional_reviewer(request: Request, db: Session) -> Reviewer | None:
    rid = request.session.get("reviewer_id")
    r = db.get(Reviewer, rid) if rid else None
    return r if r is not None and r.active else None


def register(app: FastAPI, render, secret: str):
    signer = TimestampSigner(secret, salt="form-time")

    def page(request: Request, db: Session, name: str, ctx: dict, status_code: int = 200):
        ctx = dict(ctx)
        ctx.setdefault("me", optional_reviewer(request, db))
        ctx["public"] = True
        ctx["form_t"] = signer.sign(b"t").decode()
        ctx.setdefault("REASONS_QA", fbk.REASONS_QA)
        ctx.setdefault("REASONS_DATA", fbk.REASONS_DATA)
        ctx.setdefault("ROLES", fbk.ROLES_AR)
        return render(request, name, ctx, status_code)

    def rate_limited(request: Request, db: Session):
        return page(request, db, "pub_message.html", dict(
            title="أرسلت كثيراً في وقت قصير",
            message="شكراً لحماسك! لحماية الموقع من الرسائل الآلية نقبل عدداً محدوداً من الرسائل من كل جهاز. حاول مرة أخرى بعد قليل.",
        ), 429)

    def spam_check(request: Request, db: Session, form: dict, text_form: bool):
        """Returns None if OK; "silent" to drop quietly (bots); or a response to send back."""
        check_csrf(request, form.get("csrf"))
        if (form.get("website") or "").strip():  # honeypot: hidden from people
            return "silent"
        try:
            age = signer.unsign((form.get("t") or "").encode(), max_age=60 * 60 * 24, return_timestamp=True)[1]
        except SignatureExpired:
            age = None
        except BadSignature:
            raise HTTPException(400, "انتهت صلاحية الصفحة، أعد تحميلها وحاول مجدداً")
        if age is None:
            raise HTTPException(400, "انتهت صلاحية الصفحة، أعد تحميلها وحاول مجدداً")
        from datetime import datetime, timezone
        if text_form and (datetime.now(timezone.utc) - age).total_seconds() < MIN_SECONDS:
            return "silent"
        key = client_key(request)
        bucket = "text" if text_form else "confirm"
        if not fbk.limiter.allow("all_" + bucket, "site", fbk.LIMITS["all_" + bucket]) or \
                not fbk.limiter.allow(bucket, key, fbk.LIMITS[bucket]):
            return rate_limited(request, db)
        return None

    def remember(request: Request, fb: Feedback):
        mine = [i for i in request.session.get("my_fb", []) if isinstance(i, int)][-49:]
        mine.append(fb.id)
        request.session["my_fb"] = mine

    def saved(request: Request, db: Session, fb: Feedback, back: str):
        db.add(fb)
        db.commit()
        remember(request, fb)
        request.session["back"] = back
        return RedirectResponse(f"/thanks?fb={fb.id}", status_code=303)

    def silent_thanks(request: Request, back: str):
        request.session["back"] = back
        return RedirectResponse("/thanks", status_code=303)

    def who(form: dict) -> dict:
        role = form.get("role", "")
        return {"name": fbk.clean(form.get("person", ""), 120), "role": role if role in fbk.ROLES_AR else ""}

    # -------------------------------------------------------------- home
    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    def home(request: Request, db: Session = Depends(get_db)):
        entries = db.scalars(select(Entry)).all()
        statuses = st.all_statuses(db)
        topics = sorted({e.topic for e in entries if e.topic})
        accepted = len(db.scalars(select(Feedback.id).where(Feedback.status == "accepted")).all())
        return page(request, db, "pub_home.html", dict(
            n_entries=len(entries), n_safety=sum(e.safety_critical for e in entries),
            n_approved=sum(statuses[e.id].status == "approved" for e in entries),
            n_cards=len(db.scalars(select(CropCard.id)).all()),
            n_datasets=len(db.scalars(select(CatalogueItem.id).where(CatalogueItem.kind == "dataset")).all()),
            n_orgs=len(db.scalars(select(CatalogueItem.id).where(CatalogueItem.kind == "organisation")).all()),
            topics=topics, accepted=accepted,
        ))

    @app.get("/about", response_class=HTMLResponse, include_in_schema=False)
    def about(request: Request, db: Session = Depends(get_db)):
        return page(request, db, "pub_about.html", {})

    # ---------------------------------------------------------------- Q&A
    def display_answer(db: Session, entry: Entry):
        pubs = fbk.published_for(db, "entry", entry.id, entry.content_hash)
        corr = [f for f in pubs if f.kind == "correction" and f.final_text.strip()]
        confirms = [f for f in pubs if f.kind == "confirm"]
        return (corr[-1] if corr else None), confirms, [f for f in pubs if f.kind == "correction"]

    @app.get("/q", response_class=HTMLResponse, include_in_schema=False)
    def qa_list(request: Request, q: str = "", topic: str = "", safety: str = "", page_: int = 1,
                db: Session = Depends(get_db)):
        page_ = int(request.query_params.get("page", page_) or 1) if str(request.query_params.get("page", "1")).isdigit() else 1
        rows = db.scalars(select(Entry).order_by(Entry.safety_critical.desc(), Entry.id)).all()
        all_topics = sorted({e.topic for e in rows if e.topic})
        if topic:
            rows = [e for e in rows if e.topic == topic]
        if safety == "yes":
            rows = [e for e in rows if e.safety_critical]
        if q.strip():
            rows = [e for e in rows if fbk.matches(q, e.question, e.answer, e.topic, e.id)]
        statuses = st.all_statuses(db)
        total = len(rows)
        pages = max(1, math.ceil(total / PAGE_SIZE))
        page_ = min(max(1, page_), pages)
        shown = rows[(page_ - 1) * PAGE_SIZE: page_ * PAGE_SIZE]
        filters = dict(q=q, topic=topic, safety=safety)
        return page(request, db, "pub_qa_list.html", dict(
            entries=shown, statuses=statuses, PUBLIC_STATUS=PUBLIC_STATUS, topics=all_topics, filters=filters,
            total=total, page=page_, pages=pages,
            qs=lambda **kw: "&".join(f"{k}={v}" for k, v in {**filters, **kw}.items() if v not in ("", None)),
        ))

    def get_entry(db: Session, entry_id: str) -> Entry:
        entry = db.get(Entry, entry_id)
        if entry is None:
            raise HTTPException(404, "لم يتم العثور على هذا السؤال")
        return entry

    @app.get("/q/{entry_id}", response_class=HTMLResponse, include_in_schema=False)
    def qa_detail(request: Request, entry_id: str, db: Session = Depends(get_db)):
        entry = get_entry(db, entry_id)
        es = st.compute(entry)
        correction, confirms, corrections = display_answer(db, entry)
        rec = it.record_of(entry)
        istat = it.item_statuses(db, [entry.id])
        images = [i for i in it.images_of(rec)
                  if istat.get((entry.id, "image", i["id"]), it.ItemStatus()).status != "rejected"]
        knowledge = [k for k in it.knowledge_items_of(rec)
                     if istat.get((entry.id, "knowledge", k["id"]), it.ItemStatus()).status != "rejected"]
        confirmed = f"entry:{entry.id}" in request.session.get("confirmed", [])
        return page(request, db, "pub_qa.html", dict(
            entry=entry, es=es, pstatus=PUBLIC_STATUS[es.status], correction=correction,
            confirms=confirms, corrections=corrections, images=images, knowledge=knowledge,
            sources=json.loads(entry.sources_json or "[]"), source_note=rec.get("source_note", ""),
            related_cards=[cc.card_summary(c) for c in cc.cards_for_entry(db, entry.id)],
            role_counts=_role_counts(confirms), already=confirmed,
        ))

    @app.post("/q/{entry_id}/confirm", include_in_schema=False)
    async def qa_confirm(request: Request, entry_id: str, db: Session = Depends(get_db)):
        entry = get_entry(db, entry_id)
        form = dict(await request.form())
        back = f"/q/{entry.id}"
        res = spam_check(request, db, form, text_form=False)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        key = f"entry:{entry.id}"
        done = request.session.get("confirmed", [])
        if key in done:
            request.session["back"] = back
            return RedirectResponse("/thanks?again=1", status_code=303)
        request.session["confirmed"] = (done + [key])[-300:]
        text = display_answer(db, entry)[0]
        return saved(request, db, Feedback(
            target_type="entry", target_id=entry.id, kind="confirm", content_hash=entry.content_hash,
            original_text=text.final_text if text else entry.answer, **who(form)), back)

    @app.get("/q/{entry_id}/fix", response_class=HTMLResponse, include_in_schema=False)
    def qa_fix_page(request: Request, entry_id: str, db: Session = Depends(get_db)):
        entry = get_entry(db, entry_id)
        corr = display_answer(db, entry)[0]
        current = corr.final_text if corr else entry.answer
        return page(request, db, "pub_fix.html", dict(
            title="اقترح تصحيحاً", back=f"/q/{entry.id}", action=f"/q/{entry.id}/fix",
            heading=entry.question, quoted=current, reasons=fbk.REASONS_QA, safety=entry.safety_critical,
            form={"suggested_text": current}, error=None, mode="correction",
            suggested_label="اكتب الجواب الصحيح (عدّل النص مباشرة)",
        ))

    @app.post("/q/{entry_id}/fix", include_in_schema=False)
    async def qa_fix(request: Request, entry_id: str, db: Session = Depends(get_db)):
        entry = get_entry(db, entry_id)
        form = dict(await request.form())
        back = f"/q/{entry.id}"
        corr = display_answer(db, entry)[0]
        current = corr.final_text if corr else entry.answer
        res = spam_check(request, db, form, text_form=True)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        err, data = _validate_correction(form, current, fbk.REASONS_QA)
        if err:
            return page(request, db, "pub_fix.html", dict(
                title="اقترح تصحيحاً", back=back, action=f"/q/{entry.id}/fix", heading=entry.question,
                quoted=current, reasons=fbk.REASONS_QA, safety=entry.safety_critical, form=form, error=err,
                mode="correction", suggested_label="اكتب الجواب الصحيح (عدّل النص مباشرة)"), 400)
        return saved(request, db, Feedback(
            target_type="entry", target_id=entry.id, kind="correction", content_hash=entry.content_hash,
            original_text=current, **data, **who(form)), back)

    # ---------------------------------------------------------- crop cards
    @app.get("/crops", response_class=HTMLResponse, include_in_schema=False)
    def crops_list(request: Request, q: str = "", category: str = "", db: Session = Depends(get_db)):
        cards = db.scalars(select(CropCard).order_by(CropCard.category, CropCard.crop_ar)).all()
        cats = sorted({c.category for c in cards if c.category})
        if category:
            cards = [c for c in cards if c.category == category]
        if q.strip():
            cards = [c for c in cards if fbk.matches(q, c.crop_ar, c.crop_en, c.raw_json)]
        return page(request, db, "pub_crops.html", dict(
            cards=[cc.card_summary(c) for c in cards], cats=cats, filters=dict(q=q, category=category)))

    def get_card(db: Session, card_id: str) -> CropCard:
        card = db.get(CropCard, card_id)
        if card is None:
            raise HTTPException(404, "لم يتم العثور على هذه البطاقة")
        return card

    @app.get("/crops/{card_id}", response_class=HTMLResponse, include_in_schema=False)
    def crop_detail(request: Request, card_id: str, db: Session = Depends(get_db)):
        card = get_card(db, card_id)
        rec = cc.card_record(card)
        facts = cc.facts_of(rec)
        fact_ids = {f["id"] for f in facts}
        pubs = fbk.published_for(db, "card", card.id)
        fixes: dict[str, list] = {}
        for f in pubs:
            if f.kind == "correction" and (not f.item_id or f.item_id in fact_ids):
                fixes.setdefault(f.item_id, []).append(f)
        cst = cc.card_item_statuses(db, [card.id])
        sections: dict[str, list] = {}
        for f in facts:
            if cst.get((card.id, "fact", f["id"]), it.ItemStatus()).status == "rejected" and f["id"] not in fixes:
                f["hidden_rejected"] = True
            sections.setdefault(f["section_label"], []).append(f)
        images = [i for i in it.images_of(rec) if cst.get((card.id, "image", i["id"]), it.ItemStatus()).status != "rejected"]
        related = [e for e in (db.get(Entry, x) for x in rec.get("related_qa_ids") or []) if e is not None]
        return page(request, db, "pub_crop.html", dict(
            card=card, rec=rec, sections=sections, fixes=fixes, images=images, related=related,
            confirmed=set(request.session.get("confirmed", [])),
            sources=[x for x in rec.get("sources") or [] if isinstance(x, dict)],
        ))

    def find_fact(rec: dict, fact_id: str) -> dict | None:
        return next((f for f in cc.facts_of(rec) if f["id"] == fact_id), None)

    @app.post("/crops/{card_id}/confirm", include_in_schema=False)
    async def crop_confirm(request: Request, card_id: str, db: Session = Depends(get_db)):
        card = get_card(db, card_id)
        form = dict(await request.form())
        fact = find_fact(cc.card_record(card), form.get("fact", ""))
        if fact is None:
            raise HTTPException(404, "لم يتم العثور على هذه المعلومة")
        back = f"/crops/{card.id}#fact-{fact['id']}"
        res = spam_check(request, db, form, text_form=False)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        key = f"card:{card.id}:{fact['id']}"
        done = request.session.get("confirmed", [])
        if key in done:
            request.session["back"] = back
            return RedirectResponse("/thanks?again=1", status_code=303)
        request.session["confirmed"] = (done + [key])[-300:]
        return saved(request, db, Feedback(
            target_type="card", target_id=card.id, item_id=fact["id"], kind="confirm", content_hash=fact["id"],
            original_text=f"{fact['section_label']}: {fact['text']}", **who(form)), back)

    def crop_fix_ctx(card: CropCard, fact: dict | None, form: dict, error):
        rec = cc.card_record(card)
        quoted = f"{fact['section_label']}: {fact['text']}" if fact else (rec.get("summary_syrian") or card.crop_ar)
        return dict(
            title="اقترح تصحيحاً", back=f"/crops/{card.id}" + (f"#fact-{fact['id']}" if fact else ""),
            action=f"/crops/{card.id}/fix" + (f"?fact={fact['id']}" if fact else ""),
            heading=f"بطاقة {card.crop_ar}", quoted=quoted, reasons=fbk.REASONS_QA, safety=False,
            form=form, error=error, mode="correction",
            suggested_label="اكتب المعلومة الصحيحة" + (" (عدّل النص مباشرة)" if fact else ""))

    @app.get("/crops/{card_id}/fix", response_class=HTMLResponse, include_in_schema=False)
    def crop_fix_page(request: Request, card_id: str, fact: str = "", db: Session = Depends(get_db)):
        card = get_card(db, card_id)
        f = find_fact(cc.card_record(card), fact) if fact else None
        return page(request, db, "pub_fix.html", crop_fix_ctx(card, f, {"suggested_text": f["text"] if f else ""}, None))

    @app.post("/crops/{card_id}/fix", include_in_schema=False)
    async def crop_fix(request: Request, card_id: str, fact: str = "", db: Session = Depends(get_db)):
        card = get_card(db, card_id)
        f = find_fact(cc.card_record(card), fact) if fact else None
        form = dict(await request.form())
        back = f"/crops/{card.id}"
        res = spam_check(request, db, form, text_form=True)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        err, data = _validate_correction(form, f["text"] if f else "", fbk.REASONS_QA)
        if err:
            return page(request, db, "pub_fix.html", crop_fix_ctx(card, f, form, err), 400)
        return saved(request, db, Feedback(
            target_type="card", target_id=card.id, item_id=f["id"] if f else "", kind="correction",
            content_hash=f["id"] if f else "", original_text=crop_fix_ctx(card, f, {}, None)["quoted"],
            **data, **who(form)), back + (f"#fact-{f['id']}" if f else ""))

    # ----------------------------------------------- datasets and organisations
    @app.get("/data", response_class=HTMLResponse, include_in_schema=False)
    def data_list(request: Request, kind: str = "dataset", q: str = "", category: str = "",
                  db: Session = Depends(get_db)):
        kind = kind if kind in cat.KINDS else "dataset"
        rows = db.scalars(select(CatalogueItem).where(CatalogueItem.kind == kind)
                          .order_by(CatalogueItem.community.desc(), CatalogueItem.name)).all()
        cats = sorted({r.category for r in rows if r.category})
        if category:
            rows = [r for r in rows if r.category == category]
        if q.strip():
            rows = [r for r in rows if fbk.matches(q, r.name, r.raw_json)]
        total = len(rows)
        pg = request.query_params.get("page", "1")
        page_ = int(pg) if pg.isdigit() else 1
        pages = max(1, math.ceil(total / PAGE_SIZE))
        page_ = min(max(1, page_), pages)
        shown = rows[(page_ - 1) * PAGE_SIZE: page_ * PAGE_SIZE]
        filters = dict(kind=kind, q=q, category=category)
        return page(request, db, "pub_data_list.html", dict(
            items=shown, summary=cat.summary_text, cats=cats, filters=filters, total=total, page=page_, pages=pages,
            CAT_LABELS=cat.CATEGORY_LABELS_AR, KIND_LABELS=cat.KIND_LABELS_AR,
            qs=lambda **kw: "&".join(f"{k}={v}" for k, v in {**filters, **kw}.items() if v not in ("", None)),
        ))

    def get_item(db: Session, item_id: str) -> CatalogueItem:
        item = db.get(CatalogueItem, item_id)
        if item is None:
            raise HTTPException(404, "لم يتم العثور على هذا المصدر")
        return item

    def new_form_ctx(form: dict, error):
        return dict(form=form, error=error, KIND_LABELS=cat.KIND_LABELS_AR, CAT_LABELS=cat.CATEGORY_LABELS_AR)

    @app.get("/data/new", response_class=HTMLResponse, include_in_schema=False)
    def data_new_page(request: Request, kind: str = "dataset", db: Session = Depends(get_db)):
        return page(request, db, "pub_data_new.html", new_form_ctx({"kind": kind if kind in cat.KINDS else "dataset"}, None))

    @app.post("/data/new", include_in_schema=False)
    async def data_new(request: Request, db: Session = Depends(get_db)):
        form = dict(await request.form())
        res = spam_check(request, db, form, text_form=True)
        if res == "silent":
            return silent_thanks(request, "/data")
        if res is not None:
            return res
        kind = form.get("kind") if form.get("kind") in cat.KINDS else "dataset"
        payload = {
            "kind": kind, "name": fbk.clean(form.get("name", ""), 300), "url": fbk.clean(form.get("url", ""), 1000),
            "publisher": fbk.clean(form.get("publisher", ""), 300), "license": fbk.clean(form.get("license", ""), 300),
            "category": form.get("category") if form.get("category") in cat.CATEGORY_LABELS_AR else "",
            "description": fbk.clean(form.get("description", ""), 2000),
        }
        err = None
        if not payload["name"]:
            err = "اكتب اسم المصدر أو الجهة."
        elif not _safe_url(payload["url"]):
            err = "ضع رابطاً يبدأ بـ https:// حتى يتمكن المراجع من فتحه."
        elif fbk.too_many_links(payload["description"]):
            err = "الرسالة فيها روابط كثيرة. اترك رابطاً واحداً أو اثنين."
        if err:
            return page(request, db, "pub_data_new.html", new_form_ctx(form, err), 400)
        return saved(request, db, Feedback(
            target_type="new", target_id="", kind="suggestion", message=payload["description"],
            source=payload["url"], payload_json=json.dumps(payload, ensure_ascii=False),
            original_text="", **who(form)), "/data" + ("?kind=organisation" if kind == "organisation" else ""))

    @app.get("/data/{item_id}", response_class=HTMLResponse, include_in_schema=False)
    def data_detail(request: Request, item_id: str, db: Session = Depends(get_db)):
        item = get_item(db, item_id)
        pubs = fbk.published_for(db, "catalogue", item.id)
        return page(request, db, "pub_data.html", dict(
            item=item, fields=cat.fields_of(item), KIND_LABELS=cat.KIND_LABELS_AR, CAT_LABELS=cat.CATEGORY_LABELS_AR,
            corrections=[f for f in pubs if f.kind == "correction"], comments=[f for f in pubs if f.kind == "comment"],
            confirms=[f for f in pubs if f.kind == "confirm" and f.content_hash == item.content_hash],
            already=f"data:{item.id}" in request.session.get("confirmed", []),
        ))

    @app.post("/data/{item_id}/confirm", include_in_schema=False)
    async def data_confirm(request: Request, item_id: str, db: Session = Depends(get_db)):
        item = get_item(db, item_id)
        form = dict(await request.form())
        back = f"/data/{item.id}"
        res = spam_check(request, db, form, text_form=False)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        key = f"data:{item.id}"
        done = request.session.get("confirmed", [])
        if key in done:
            request.session["back"] = back
            return RedirectResponse("/thanks?again=1", status_code=303)
        request.session["confirmed"] = (done + [key])[-300:]
        return saved(request, db, Feedback(
            target_type="catalogue", target_id=item.id, kind="confirm", content_hash=item.content_hash,
            original_text=cat.display_text(item), **who(form)), back)

    def data_fix_ctx(item: CatalogueItem, mode: str, form: dict, error):
        comment = mode == "comment"
        return dict(
            title="أضف تعليقاً" if comment else "اقترح تصحيحاً", back=f"/data/{item.id}",
            action=f"/data/{item.id}/fix?mode={mode}", heading=item.name, quoted=cat.display_text(item),
            reasons={} if comment else fbk.REASONS_DATA, safety=False, form=form, error=error, mode=mode,
            suggested_label="المعلومة الصحيحة (مثلاً الرابط الجديد أو الترخيص الصحيح)")

    @app.get("/data/{item_id}/fix", response_class=HTMLResponse, include_in_schema=False)
    def data_fix_page(request: Request, item_id: str, mode: str = "correction", db: Session = Depends(get_db)):
        item = get_item(db, item_id)
        mode = "comment" if mode == "comment" else "correction"
        return page(request, db, "pub_fix.html", data_fix_ctx(item, mode, {}, None))

    @app.post("/data/{item_id}/fix", include_in_schema=False)
    async def data_fix(request: Request, item_id: str, mode: str = "correction", db: Session = Depends(get_db)):
        item = get_item(db, item_id)
        mode = "comment" if mode == "comment" else "correction"
        form = dict(await request.form())
        back = f"/data/{item.id}"
        res = spam_check(request, db, form, text_form=True)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        if mode == "comment":
            msg = fbk.clean(form.get("message", ""))
            err = "اكتب تعليقك." if not msg else (
                "الرسالة فيها روابط كثيرة. اترك رابطاً واحداً أو اثنين." if fbk.too_many_links(msg) else None)
            data = {"message": msg, "source": fbk.clean(form.get("source", ""), 1000)}
        else:
            err, data = _validate_correction(form, "", fbk.REASONS_DATA)
        if err:
            return page(request, db, "pub_fix.html", data_fix_ctx(item, mode, form, err), 400)
        return saved(request, db, Feedback(
            target_type="catalogue", target_id=item.id, kind=mode, content_hash=item.content_hash,
            original_text=cat.display_text(item), **data, **who(form)), back)


    # ------------------------------------------------------ guides and photos
    @app.get("/guides", response_class=HTMLResponse, include_in_schema=False)
    def guides(request: Request, db: Session = Depends(get_db)):
        return page(request, db, "pub_guides.html", {"pages": PAGES})

    @app.get("/guides/{slug}", response_class=HTMLResponse, include_in_schema=False)
    def guide(request: Request, slug: str, db: Session = Depends(get_db)):
        from .mdlite import render as md
        meta = PAGES.get(slug)
        if meta is None:
            raise HTTPException(404, "لم يتم العثور على هذه الصفحة")
        text = project_file(meta["file"])
        pubs = fbk.published_for(db, "page", slug)
        return page(request, db, "pub_guide.html", dict(
            slug=slug, meta=meta, body=md(text) if text else "", corrections=[f for f in pubs if f.kind == "correction"],
            comments=[f for f in pubs if f.kind == "comment"]))

    def page_fix_ctx(slug: str, mode: str, form: dict, error):
        comment = mode == "comment"
        return dict(title="أضف تعليقاً" if comment else "اقترح تصحيحاً", back=f"/guides/{slug}",
                    action=f"/guides/{slug}/fix?mode={mode}", heading=PAGES[slug]["title"], quoted="",
                    reasons={} if comment else fbk.REASONS_QA, safety=False, form=form, error=error, mode=mode,
                    suggested_label="النص الصحيح (انسخ الجملة الخاطئة وصحّحها)")

    @app.get("/guides/{slug}/fix", response_class=HTMLResponse, include_in_schema=False)
    def guide_fix_page(request: Request, slug: str, mode: str = "correction", db: Session = Depends(get_db)):
        if slug not in PAGES:
            raise HTTPException(404)
        return page(request, db, "pub_fix.html", page_fix_ctx(slug, "comment" if mode == "comment" else "correction", {}, None))

    @app.post("/guides/{slug}/fix", include_in_schema=False)
    async def guide_fix(request: Request, slug: str, mode: str = "correction", db: Session = Depends(get_db)):
        if slug not in PAGES:
            raise HTTPException(404)
        mode = "comment" if mode == "comment" else "correction"
        form = dict(await request.form())
        back = f"/guides/{slug}"
        res = spam_check(request, db, form, text_form=True)
        if res == "silent":
            return silent_thanks(request, back)
        if res is not None:
            return res
        if mode == "comment":
            msg = fbk.clean(form.get("message", ""))
            err = "اكتب تعليقك." if not msg else (
                "الرسالة فيها روابط كثيرة. اترك رابطاً واحداً أو اثنين." if fbk.too_many_links(msg) else None)
            data = {"message": msg, "source": fbk.clean(form.get("source", ""), 1000)}
        else:
            err, data = _validate_correction(form, "", fbk.REASONS_QA)
        if err:
            return page(request, db, "pub_fix.html", page_fix_ctx(slug, mode, form, err), 400)
        return saved(request, db, Feedback(target_type="page", target_id=slug, kind=mode, **data, **who(form)), back)

    @app.get("/photos", response_class=HTMLResponse, include_in_schema=False)
    def photos(request: Request, where: str = "", db: Session = Depends(get_db)):
        import csv as _csv
        import io as _io
        istat = it.item_statuses(db)
        shots = []
        for e in db.scalars(select(Entry).order_by(Entry.id)):
            for img in it.images_of(e):
                if istat.get((e.id, "image", img["id"]), it.ItemStatus()).status == "rejected":
                    continue
                shots.append({"img": img, "href": f"/q/{e.id}", "label": e.question})
        for c in db.scalars(select(CropCard).order_by(CropCard.id)):
            for img in it.images_of(cc.card_record(c)):
                shots.append({"img": img, "href": f"/crops/{c.id}", "label": f"بطاقة {c.crop_ar}"})
        locs = sorted({s_["img"]["location_status"] for s_ in shots})
        if where in it.LOCATION_LABELS_AR:
            shots = [s_ for s_ in shots if s_["img"]["location_status"] == where]
        summary = []
        raw = project_file("../images/image_bank_summary_v1.csv")
        if raw:
            for row in _csv.DictReader(_io.StringIO(raw)):
                summary.append(row)
        return page(request, db, "pub_photos.html", dict(
            shots=shots, locs=locs, where=where, summary=summary, LOCATION_LABELS=it.LOCATION_LABELS_AR))

    # --------------------------------------------------------------- thanks
    @app.get("/thanks", response_class=HTMLResponse, include_in_schema=False)
    def thanks(request: Request, fb: int = 0, again: int = 0, db: Session = Depends(get_db)):
        item = db.get(Feedback, fb) if fb and fb in request.session.get("my_fb", []) else None
        return page(request, db, "pub_thanks.html", dict(
            fb=item, again=bool(again), back=request.session.get("back") or "/", next_q=_next_unconfirmed(request, db)))

    @app.post("/thanks/{fb_id}/role", include_in_schema=False)
    async def thanks_role(request: Request, fb_id: int, db: Session = Depends(get_db)):
        form = dict(await request.form())
        check_csrf(request, form.get("csrf"))
        if fb_id not in request.session.get("my_fb", []):
            raise HTTPException(404)
        item = db.get(Feedback, fb_id)
        if item is None or item.status != "pending":
            raise HTTPException(404)
        w = who(form)
        if w["role"]:
            item.role = w["role"]
        if w["name"]:
            item.name = w["name"]
        db.commit()
        return RedirectResponse(f"/thanks?fb={fb_id}&role=1", status_code=303)

    def _next_unconfirmed(request: Request, db: Session) -> Entry | None:
        done = set(request.session.get("confirmed", []))
        mine = {f.target_id for f in db.scalars(select(Feedback).where(Feedback.id.in_(request.session.get("my_fb", []) or [0])))}
        for e in db.scalars(select(Entry).order_by(Entry.safety_critical.desc(), Entry.id)):
            if f"entry:{e.id}" not in done and e.id not in mine:
                return e
        return None


def _role_counts(confirms: list[Feedback]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for f in confirms:
        label = fbk.ROLES_AR.get(f.role, "زائر")
        counts[label] = counts.get(label, 0) + 1
    return sorted(counts.items(), key=lambda kv: -kv[1])


def _validate_correction(form: dict, current: str, reasons: dict) -> tuple[str | None, dict]:
    reason = form.get("reason", "")
    reason = reason if reason in reasons else ""
    message = fbk.clean(form.get("message", ""))
    suggested = fbk.clean(form.get("suggested_text", ""), 20_000)
    if suggested.strip() == (current or "").strip():
        suggested = ""
    source = fbk.clean(form.get("source", ""), 1000)
    if not message and not suggested:
        return "اكتب ما الخطأ، أو عدّل النص ليصبح صحيحاً. يكفي سطر واحد.", {}
    if fbk.too_many_links(message, suggested, source):
        return "الرسالة فيها روابط كثيرة. اترك رابطاً واحداً أو اثنين.", {}
    return None, {"reason": reason, "message": message, "suggested_text": suggested, "source": source}
