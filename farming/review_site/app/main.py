"""Expert review site for the Syrian farming Q&A collection."""
import csv
import io
import json
import math
import os
from collections import Counter
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from starlette.middleware.sessions import SessionMiddleware

from . import status as st
from .auth import (LoginRequired, check_csrf, csrf_token, current_admin, current_agent,
                   current_reviewer, find_reviewer_by_code, hash_secret, new_code)
from .db import get_db, init_engine, SessionLocal
from . import cards as cc
from . import items as it
from . import catalogue as cat
from . import feedback as fbk
from . import public
from .importer import extra_fields, import_lines
from .models import (AgentKey, AgentNote, CardItemReview, CatalogueItem, CropCard, Entry, Feedback, FeedbackVote,
                     ItemReview, Review, Reviewer, now)

BASE_DIR = Path(__file__).resolve().parent
PAGE_SIZE = 20
MAX_TEXT = 20_000


def create_app(database_url: str | None = None) -> FastAPI:
    production = os.environ.get("APP_ENV", "").lower() == "production"
    if production and not (database_url or os.environ.get("DATABASE_URL")):
        raise RuntimeError("DATABASE_URL must be set when APP_ENV=production")
    init_engine(database_url)
    _bootstrap_admin()
    if production or os.environ.get("AUTO_IMPORT") == "1":
        _auto_import()

    app = FastAPI(title="مراجعة أسئلة وأجوبة الزراعة", docs_url="/api/docs", redoc_url=None)
    secret = os.environ.get("SECRET_KEY")
    if not secret:
        if production:
            raise RuntimeError("SECRET_KEY must be set when APP_ENV=production")
        secret = "dev-only-insecure-secret"
    app.add_middleware(
        SessionMiddleware,
        secret_key=secret,
        session_cookie="review_session",
        max_age=60 * 60 * 24 * 30,
        same_site="lax",
        https_only=production or os.environ.get("COOKIE_SECURE", "").lower() in ("1", "true", "yes"),
    )
    app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
    templates = Jinja2Templates(directory=BASE_DIR / "templates")
    templates.env.globals.update(
        STATUS_LABELS=st.STATUS_LABELS_AR, VERDICT_LABELS=st.VERDICT_LABELS_AR,
        ITEM_VERDICT_LABELS=it.ITEM_VERDICT_LABELS_AR, ITEM_STATUS_LABELS=it.ITEM_STATUS_LABELS_AR,
        LOCATION_LABELS=it.LOCATION_LABELS_AR, SOURCE_TYPE_LABELS=it.SOURCE_TYPE_LABELS_AR,
        CARD_SOURCE_TYPE_LABELS=cc.CARD_SOURCE_TYPE_LABELS_AR, CONF_LABELS=cc.CONF_LABELS_AR,
    )
    templates.env.filters["dt"] = lambda d: d.strftime("%Y-%m-%d %H:%M") if d else ""
    templates.env.globals.update(
        FB_KIND_LABELS=fbk.KIND_LABELS_AR, FB_STATUS_LABELS=fbk.STATUS_LABELS_AR, FB_TARGET_LABELS=fbk.TARGET_LABELS_AR,
        ROLE_LABELS=fbk.ROLES_AR, REASON_LABELS={**fbk.REASONS_QA, **fbk.REASONS_DATA},
        PUBLIC_INDEXING=os.environ.get("PUBLIC_INDEXING", "").lower() in ("1", "true", "yes"),
    )

    def render(request: Request, name: str, ctx: dict | None = None, status_code: int = 200):
        ctx = dict(ctx or {})
        ctx.setdefault("me", None)
        ctx.setdefault("public", False)
        ctx["csrf"] = csrf_token(request)
        if ctx["me"] is not None:
            with SessionLocal() as db_:
                ctx["queue_pending"] = fbk.pending_count(db_)
        return templates.TemplateResponse(request, name, ctx, status_code=status_code)

    public.register(app, render, secret)

    @app.exception_handler(LoginRequired)
    async def _login_required(request: Request, exc: LoginRequired):
        return RedirectResponse("/login", status_code=303)

    # ---------------------------------------------------------------- sign-in
    @app.get("/login", response_class=HTMLResponse, include_in_schema=False)
    def login_page(request: Request, code: str = ""):
        # The code from an invite link is only pre-filled; signing in needs a tap (POST),
        # so link previews in chat apps don't sign anyone in.
        return render(request, "login.html", {"code": code[:200], "error": None})

    @app.post("/login", include_in_schema=False)
    def login(request: Request, code: str = Form(""), csrf: str = Form(""), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        reviewer = find_reviewer_by_code(db, code)
        if reviewer is None:
            return render(request, "login.html", {"code": "", "error": "رمز الدخول غير صحيح أو أُلغي."}, 400)
        reviewer.last_login_at = now()
        db.commit()
        request.session.clear()
        request.session["reviewer_id"] = reviewer.id
        return RedirectResponse("/entries", status_code=303)

    @app.post("/logout", include_in_schema=False)
    def logout(request: Request, csrf: str = Form("")):
        check_csrf(request, csrf)
        request.session.clear()
        return RedirectResponse("/", status_code=303)

    # ---------------------------------------------------------------- entries
    @app.get("/entries", response_class=HTMLResponse, include_in_schema=False)
    def entries(request: Request, topic: str = "", safety: str = "", status: str = "", mine: str = "",
                q: str = "", source_type: str = "", images: str = "", page: int = 1,
                me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        stmt = select(Entry)
        if topic:
            stmt = stmt.where(Entry.topic == topic)
        if safety == "yes":
            stmt = stmt.where(Entry.safety_critical.is_(True))
        elif safety == "no":
            stmt = stmt.where(Entry.safety_critical.is_(False))
        if q.strip():
            like = f"%{q.strip()}%"
            stmt = stmt.where(or_(Entry.question.like(like), Entry.answer.like(like), Entry.id.like(like)))
        rows = db.scalars(stmt.order_by(Entry.safety_critical.desc(), Entry.id)).all()
        statuses = st.all_statuses(db)
        my_reviewed = {r.entry_id for r in db.scalars(select(Review).where(Review.reviewer_id == me.id))}
        if status in st.STATUSES:
            rows = [e for e in rows if statuses[e.id].status == status]
        elif status == "open":  # anything not yet settled
            rows = [e for e in rows if statuses[e.id].status in ("unreviewed", "needs_second")]
        if mine == "todo":
            rows = [e for e in rows if e.id not in my_reviewed]
        if source_type == "needs_check":
            rows = [e for e in rows if it.needs_check(e)]
        elif source_type:
            rows = [e for e in rows if source_type in it.source_types_of(e)]
        istat = it.item_statuses(db)
        img_of = {e.id: it.images_of(e) for e in rows}
        if images == "yes":
            rows = [e for e in rows if img_of[e.id]]
        elif images == "no":
            rows = [e for e in rows if not img_of[e.id]]
        elif images == "todo":  # has an image nobody has judged yet
            rows = [e for e in rows if any(istat.get((e.id, "image", i["id"]), it.ItemStatus()).status == "unreviewed"
                                           for i in img_of[e.id])]
        elif images in it.LOCATION_LABELS_AR:
            rows = [e for e in rows if any(i["location_status"] == images for i in img_of[e.id])]
        total = len(rows)
        pages = max(1, math.ceil(total / PAGE_SIZE))
        page = min(max(1, page), pages)
        shown = rows[(page - 1) * PAGE_SIZE: page * PAGE_SIZE]
        topics = sorted({t for (t,) in db.execute(select(Entry.topic).distinct()) if t})
        filters = dict(topic=topic, safety=safety, status=status, mine=mine, q=q, source_type=source_type,
                       images=images)
        all_types = sorted({t for e in db.scalars(select(Entry)) for t in it.source_types_of(e)})
        return render(request, "entries.html", dict(
            me=me, entries=shown, statuses=statuses, my_reviewed=my_reviewed, topics=topics,
            source_types=all_types, img_count={e.id: len(img_of[e.id]) for e in shown},
            filters=filters, total=total, page=page, pages=pages,
            qs=lambda **kw: "&".join(f"{k}={v}" for k, v in {**filters, **kw}.items() if v not in ("", None)),
        ))

    @app.get("/entries/{entry_id}", response_class=HTMLResponse, include_in_schema=False)
    def entry_detail(request: Request, entry_id: str, saved: int = 0, me: Reviewer = Depends(current_reviewer),
                     db: Session = Depends(get_db)):
        entry = db.get(Entry, entry_id)
        if entry is None:
            raise HTTPException(404, "لم يتم العثور على هذا السؤال")
        es = st.compute(entry)
        mine = next((r for r in es.counted + es.stale if r.reviewer_id == me.id), None)
        history = sorted(entry.reviews, key=lambda r: (r.created_at, r.id), reverse=True)
        next_id = _next_todo(db, me, entry.id)
        record = it.record_of(entry)
        istat = it.item_statuses(db, [entry.id])
        mine_items = {(r.item_type, r.item_id): r for (eid, t, i), s_ in istat.items()
                      for r in s_.latest if r.reviewer_id == me.id}
        return render(request, "entry.html", dict(
            images=it.images_of(record), knowledge=it.knowledge_items_of(record),
            reference_links=it.reference_links_of(record), source_note=record.get("source_note", ""),
            image_status=record.get("image_status", ""), image_note=record.get("image_note", ""),
            item_status=lambda t, i: istat.get((entry.id, t, i), it.ItemStatus()),
            related_cards=[cc.card_summary(c) for c in cc.cards_for_entry(db, entry.id)],
            my_item=lambda t, i: mine_items.get((t, i)),
            me=me, entry=entry, es=es, mine=mine, history=history,
            sources=json.loads(entry.sources_json or "[]"),
            extras=extra_fields(entry.raw_json),
            notes=sorted(entry.notes, key=lambda n: n.created_at, reverse=True),
            note_sources=lambda n: json.loads(n.sources_json or "[]"),
            saved=bool(saved), next_id=next_id,
            public_feedback=db.scalars(select(Feedback).where(Feedback.target_type == "entry",
                                                              Feedback.target_id == entry.id)
                                       .order_by(Feedback.created_at.desc())).all(),
        ))

    @app.post("/entries/{entry_id}/review", include_in_schema=False)
    def submit_review(request: Request, entry_id: str, verdict: str = Form(...), edited_answer: str = Form(""),
                      comment: str = Form(""), specialty: str = Form(""), csrf: str = Form(""),
                      me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        entry = db.get(Entry, entry_id)
        if entry is None:
            raise HTTPException(404, "لم يتم العثور على هذا السؤال")
        if verdict not in st.VERDICTS:
            raise HTTPException(400, "اختر حكماً: موافقة أو تحتاج تعديل أو رفض")
        edited_answer = edited_answer.strip()[:MAX_TEXT]
        if edited_answer == entry.answer.strip():
            edited_answer = ""
        if verdict == "needs_edit" and not edited_answer and not comment.strip():
            raise HTTPException(400, "عند اختيار (تحتاج تعديل) اكتب الجواب المعدّل أو ملاحظة توضح المطلوب")
        specialty = specialty.strip()[:200] or me.specialty
        db.add(Review(entry_id=entry.id, reviewer_id=me.id, verdict=verdict, edited_answer=edited_answer,
                      comment=comment.strip()[:MAX_TEXT], specialty=specialty, content_hash=entry.content_hash))
        if specialty and specialty != me.specialty:
            me.specialty = specialty
        db.commit()
        return RedirectResponse(f"/entries/{entry.id}?saved=1", status_code=303)

    @app.post("/entries/{entry_id}/items/{item_type}/{item_id}/review", include_in_schema=False)
    def submit_item_review(request: Request, entry_id: str, item_type: str, item_id: str,
                           verdict: str = Form(...), comment: str = Form(""), csrf: str = Form(""),
                           me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        """Judge one image or knowledge item on its own, separately from the answer."""
        check_csrf(request, csrf)
        entry = db.get(Entry, entry_id)
        if entry is None:
            raise HTTPException(404, "لم يتم العثور على هذا السؤال")
        if item_type not in it.ITEM_TYPES:
            raise HTTPException(404, "نوع غير معروف")
        present = it.images_of(entry) if item_type == "image" else it.knowledge_items_of(entry)
        if item_id not in {x["id"] for x in present}:
            raise HTTPException(404, "لم يتم العثور على هذا العنصر")
        if verdict not in it.ITEM_VERDICTS:
            raise HTTPException(400, "اختر: مناسبة أو غير مناسبة أو تحتاج تدقيق")
        comment = comment.strip()[:MAX_TEXT]
        if verdict in ("reject", "flag") and not comment:
            raise HTTPException(400, "اكتب سبباً قصيراً عند الرفض أو طلب التدقيق")
        db.add(ItemReview(entry_id=entry.id, item_type=item_type, item_id=item_id, reviewer_id=me.id,
                          verdict=verdict, comment=comment))
        db.commit()
        anchor = ("img-" if item_type == "image" else "k-") + item_id
        return RedirectResponse(f"/entries/{entry.id}?saved=1#{anchor}", status_code=303)

    # ------------------------------------------------------------ crop cards
    @app.get("/cards", response_class=HTMLResponse, include_in_schema=False)
    def cards_list(request: Request, source_type: str = "", review: str = "", me: Reviewer = Depends(current_reviewer),
                   db: Session = Depends(get_db)):
        all_cards = db.scalars(select(CropCard).order_by(CropCard.category, CropCard.id)).all()
        rows = [cc.card_summary(c) for c in all_cards]
        types = sorted({t for r in rows for t in r["source_types"]})
        if source_type:
            rows = [r for r in rows if source_type in r["source_types"]]
        if review == "flagged":
            rows = [r for r in rows if r["flagged"] or r["needs_reviewer_check"]]
        return render(request, "cards.html", dict(me=me, cards=rows, types=types,
                                                  filters=dict(source_type=source_type, review=review)))

    @app.get("/cards/{card_id}", response_class=HTMLResponse, include_in_schema=False)
    def card_detail(request: Request, card_id: str, source_type: str = "", review: str = "", saved: int = 0,
                    me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        card = db.get(CropCard, card_id)
        if card is None:
            raise HTTPException(404, "لم يتم العثور على هذه البطاقة")
        rec = cc.card_record(card)
        facts = cc.facts_of(rec)
        if source_type:
            facts = [f for f in facts if source_type in f["source_types"]]
        if review == "flagged":
            facts = [f for f in facts if f["review"]]
        cst = cc.card_item_statuses(db, [card.id])
        mine = {(r.item_type, r.item_id): r for s_ in cst.values() for r in s_.latest if r.reviewer_id == me.id}
        related = [db.get(Entry, q) for q in rec.get("related_qa_ids") or []]
        sections: dict[str, list] = {}
        for f in facts:
            sections.setdefault(f["section_label"], []).append(f)
        return render(request, "card.html", dict(
            me=me, card=card, rec=rec, sections=sections, images=it.images_of(rec),
            related=[e for e in related if e is not None], saved=bool(saved),
            types=sorted(cc.source_types_of_card(rec)), filters=dict(source_type=source_type, review=review),
            item_status=lambda t, i: cst.get((card.id, t, i), it.ItemStatus()),
            my_item=lambda t, i: mine.get((t, i)),
            sources=[x for x in rec.get("sources") or [] if isinstance(x, dict)],
        ))

    @app.post("/cards/{card_id}/items/{item_type}/{item_id}/review", include_in_schema=False)
    def submit_card_item_review(request: Request, card_id: str, item_type: str, item_id: str,
                                verdict: str = Form(...), comment: str = Form(""), csrf: str = Form(""),
                                me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        card = db.get(CropCard, card_id)
        if card is None:
            raise HTTPException(404, "لم يتم العثور على هذه البطاقة")
        rec = cc.card_record(card)
        if item_type not in cc.CARD_ITEM_TYPES:
            raise HTTPException(404, "نوع غير معروف")
        present = cc.facts_of(rec) if item_type == "fact" else it.images_of(rec)
        if item_id not in {x["id"] for x in present}:
            raise HTTPException(404, "لم يتم العثور على هذا العنصر")
        if verdict not in it.ITEM_VERDICTS:
            raise HTTPException(400, "اختر: مناسبة أو غير مناسبة أو تحتاج تدقيق")
        comment = comment.strip()[:MAX_TEXT]
        if verdict in ("reject", "flag") and not comment:
            raise HTTPException(400, "اكتب سبباً قصيراً عند الرفض أو طلب التدقيق")
        db.add(CardItemReview(card_id=card.id, item_type=item_type, item_id=item_id, reviewer_id=me.id,
                              verdict=verdict, comment=comment))
        db.commit()
        return RedirectResponse(f"/cards/{card.id}?saved=1#{item_type}-{item_id}", status_code=303)

    def _next_todo(db: Session, me: Reviewer, after_id: str) -> str | None:
        reviewed = {r.entry_id for r in db.scalars(select(Review).where(Review.reviewer_id == me.id))}
        ids = db.scalars(select(Entry.id).order_by(Entry.safety_critical.desc(), Entry.id)).all()
        todo = [i for i in ids if i not in reviewed and i != after_id]
        return todo[0] if todo else None

    # ---------------------------------------------------- open feedback queue
    def _target_info(db: Session, fb: Feedback) -> dict:
        """Where a piece of feedback points, for the queue: title, public link, reviewer link."""
        if fb.target_type == "entry":
            e = db.get(Entry, fb.target_id)
            return {"title": e.question if e else fb.target_id, "public": f"/q/{fb.target_id}",
                    "review": f"/entries/{fb.target_id}", "safety": bool(e and e.safety_critical),
                    "stale": bool(e and fb.content_hash and fb.content_hash != e.content_hash)}
        if fb.target_type == "card":
            c = db.get(CropCard, fb.target_id)
            facts = {f["id"] for f in cc.facts_of(cc.card_record(c))} if c else set()
            return {"title": f"بطاقة {c.crop_ar}" if c else fb.target_id,
                    "public": f"/crops/{fb.target_id}" + (f"#fact-{fb.item_id}" if fb.item_id else ""),
                    "review": f"/cards/{fb.target_id}", "safety": False,
                    "stale": bool(fb.item_id and fb.item_id not in facts)}
        if fb.target_type == "catalogue":
            ci = db.get(CatalogueItem, fb.target_id)
            return {"title": ci.name if ci else fb.target_id, "public": f"/data/{fb.target_id}", "review": "",
                    "safety": False, "stale": bool(ci and fb.content_hash and fb.content_hash != ci.content_hash)}
        if fb.target_type == "page":
            return {"title": public.PAGES.get(fb.target_id, {}).get("title", fb.target_id),
                    "public": f"/guides/{fb.target_id}", "review": "", "safety": False, "stale": False}
        return {"title": "مصدر جديد مقترح", "public": "", "review": "", "safety": False, "stale": False}

    @app.get("/queue", response_class=HTMLResponse, include_in_schema=False)
    def queue(request: Request, status: str = "pending", target: str = "", kind: str = "", done: int = 0,
              me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        stmt = select(Feedback)
        if status in fbk.STATUSES:
            stmt = stmt.where(Feedback.status == status)
        if target in fbk.TARGET_TYPES:
            stmt = stmt.where(Feedback.target_type == target)
        if kind in fbk.KINDS:
            stmt = stmt.where(Feedback.kind == kind)
        rows = db.scalars(stmt.order_by(Feedback.created_at.desc(), Feedback.id.desc()).limit(300)).all()
        # Text feedback first; confirmations are grouped after it.
        rows = sorted(rows, key=lambda f: (f.kind == "confirm",))
        counts = {s: len(db.scalars(select(Feedback.id).where(Feedback.status == s)).all()) for s in fbk.STATUSES}
        return render(request, "queue.html", dict(
            me=me, rows=rows, info={f.id: _target_info(db, f) for f in rows}, counts=counts,
            filters=dict(status=status, target=target, kind=kind), done=bool(done),
            payload=lambda f: json.loads(f.payload_json or "{}"),
            agrees=lambda f: fbk.agree_votes(f), disagrees=lambda f: fbk.disagree_votes(f),
            needs_second=lambda f: fbk.needs_second(f, db), published=lambda f: fbk.is_published(f, db),
            reviewers={r.id: r for r in db.scalars(select(Reviewer))},
        ))

    @app.post("/queue/{fb_id}/decide", include_in_schema=False)
    def queue_decide(request: Request, fb_id: int, action: str = Form(...), final_text: str = Form(""),
                     note: str = Form(""), csrf: str = Form(""), back: str = Form(""),
                     me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        fb = db.get(Feedback, fb_id) or _404()
        if action not in ("accept", "reject", "reopen"):
            raise HTTPException(400, "إجراء غير معروف")
        if action == "reopen":
            fb.status, fb.decided_by, fb.decided_at = "pending", None, None
        else:
            fb.status = "accepted" if action == "accept" else "rejected"
            fb.decided_by, fb.decided_at = me.id, now()
            fb.decision_note = note.strip()[:MAX_TEXT]
            if action == "accept":
                final_text = final_text.strip()[:MAX_TEXT]
                if fb.kind == "correction" and fb.target_type == "entry" and not final_text and not fb.suggested_text:
                    raise HTTPException(400, "اكتب نص الجواب المصحّح قبل القبول، أو ارفض الاقتراح")
                fb.final_text = final_text if fb.kind in ("correction", "comment") else ""
                if fb.kind == "suggestion":
                    _publish_suggestion(db, fb)
        db.commit()
        return RedirectResponse(_safe_back(back) or "/queue?done=1", status_code=303)

    @app.post("/queue/confirms/accept-all", include_in_schema=False)
    def queue_accept_confirms(request: Request, csrf: str = Form(""), me: Reviewer = Depends(current_reviewer),
                              db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        for fb in db.scalars(select(Feedback).where(Feedback.status == "pending", Feedback.kind == "confirm")):
            fb.status, fb.decided_by, fb.decided_at = "accepted", me.id, now()
        db.commit()
        return RedirectResponse("/queue?done=1", status_code=303)

    @app.post("/queue/{fb_id}/vote", include_in_schema=False)
    def queue_vote(request: Request, fb_id: int, vote: str = Form(...), comment: str = Form(""),
                   csrf: str = Form(""), back: str = Form(""),
                   me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        fb = db.get(Feedback, fb_id) or _404()
        if vote not in fbk.VOTES:
            raise HTTPException(400, "اختر: أوافق أو لا أوافق")
        db.add(FeedbackVote(feedback_id=fb.id, reviewer_id=me.id, vote=vote, comment=comment.strip()[:MAX_TEXT]))
        db.commit()
        return RedirectResponse(_safe_back(back) or "/queue?done=1", status_code=303)

    def _publish_suggestion(db: Session, fb: Feedback):
        p = json.loads(fb.payload_json or "{}")
        kind = p.get("kind") if p.get("kind") in cat.KINDS else "dataset"
        rec = {"name": p.get("name", ""), "url": p.get("url", ""), "publisher": p.get("publisher", ""),
               "license": p.get("license", ""), "category": p.get("category", "other") or "other",
               "contents": fb.final_text or p.get("description", ""), "suggested_by_role": fbk.ROLES_AR.get(fb.role, ""),
               "accepted_feedback_id": fb.id}
        if kind == "organisation":
            rec = {"name": rec["name"], "website": rec["url"], "type": p.get("publisher", ""),
                   "what_they_do_in_syrian_farming": rec["contents"], "accepted_feedback_id": fb.id}
        if rec["name"]:
            cat.upsert(db, kind, rec, source_file="public suggestion", community=True)
            fb.target_id = cat.item_id(kind, rec["name"])

    # -------------------------------------------------------------- dashboard
    @app.get("/dashboard", response_class=HTMLResponse, include_in_schema=False)
    def dashboard(request: Request, me: Reviewer = Depends(current_reviewer), db: Session = Depends(get_db)):
        entries_ = db.scalars(select(Entry)).all()
        statuses = st.all_statuses(db)
        counts = Counter(statuses[e.id].status for e in entries_)
        safety_counts = Counter(statuses[e.id].status for e in entries_ if e.safety_critical)
        by_topic: dict[str, Counter] = {}
        for e in entries_:
            by_topic.setdefault(e.topic or "—", Counter())[statuses[e.id].status] += 1
        reviewers = db.scalars(select(Reviewer).where(Reviewer.active.is_(True))).all()
        review_counts = Counter(r.reviewer_id for r in db.scalars(select(Review)))
        note_count = len(db.scalars(select(AgentNote.id)).all())
        istat = it.item_statuses(db)
        img_status, img_loc, with_img = Counter(), Counter(), 0
        for e in entries_:
            imgs = it.images_of(e)
            with_img += bool(imgs)
            for i in imgs:
                img_status[istat.get((e.id, "image", i["id"]), it.ItemStatus()).status] += 1
                img_loc[i["location_status"]] += 1
        return render(request, "dashboard.html", dict(
            img_status=img_status, img_loc=img_loc, with_img=with_img,
            me=me, total=len(entries_), counts=counts, safety_total=sum(safety_counts.values()),
            safety_counts=safety_counts, by_topic=sorted(by_topic.items()), statuses=st.STATUSES,
            reviewers=reviewers, review_counts=review_counts, note_count=note_count,
        ))

    # ------------------------------------------------------------------ admin
    @app.get("/admin", response_class=HTMLResponse, include_in_schema=False)
    def admin(request: Request, me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        return render(request, "admin.html", dict(
            me=me, reviewers=db.scalars(select(Reviewer).order_by(Reviewer.id)).all(),
            keys=db.scalars(select(AgentKey).order_by(AgentKey.id)).all(),
            flash=request.session.pop("flash", None),
            new_code=request.session.pop("new_code", None),
            new_key=request.session.pop("new_key", None),
        ))

    def _invite_link(request: Request, code: str) -> str:
        base = os.environ.get("PUBLIC_BASE_URL") or str(request.base_url).rstrip("/")
        return f"{base.rstrip('/')}/login?code={code}"

    @app.post("/admin/reviewers", include_in_schema=False)
    def admin_add_reviewer(request: Request, name: str = Form(...), specialty: str = Form(""),
                           contact: str = Form(""), is_admin: str = Form(""), csrf: str = Form(""),
                           me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        code = new_code()
        r = Reviewer(name=name.strip()[:200] or "مراجع", specialty=specialty.strip()[:200],
                     contact=contact.strip()[:200], code_hash=hash_secret(code), is_admin=bool(is_admin))
        db.add(r)
        db.commit()
        request.session["new_code"] = {"name": r.name, "code": code, "link": _invite_link(request, code)}
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/reviewers/{rid}/reset-code", include_in_schema=False)
    def admin_reset_code(request: Request, rid: int, csrf: str = Form(""),
                         me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        r = db.get(Reviewer, rid) or _404()
        code = new_code()
        r.code_hash = hash_secret(code)
        r.active = True
        db.commit()
        request.session["new_code"] = {"name": r.name, "code": code, "link": _invite_link(request, code)}
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/reviewers/{rid}/toggle", include_in_schema=False)
    def admin_toggle_reviewer(request: Request, rid: int, csrf: str = Form(""),
                              me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        r = db.get(Reviewer, rid) or _404()
        if r.id == me.id:
            raise HTTPException(400, "لا يمكنك إيقاف حسابك")
        r.active = not r.active
        db.commit()
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/agent-keys", include_in_schema=False)
    def admin_add_key(request: Request, name: str = Form(...), csrf: str = Form(""),
                      me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        key = "agk_" + new_code()
        db.add(AgentKey(name=name.strip()[:200] or "agent", key_hash=hash_secret(key)))
        db.commit()
        request.session["new_key"] = {"name": name.strip(), "key": key}
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/agent-keys/{kid}/revoke", include_in_schema=False)
    def admin_revoke_key(request: Request, kid: int, csrf: str = Form(""),
                         me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        k = db.get(AgentKey, kid) or _404()
        k.active = False
        db.commit()
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/import", include_in_schema=False)
    async def admin_import(request: Request, file: UploadFile = File(...), csrf: str = Form(""),
                           me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        data = await file.read()
        result = import_lines(db, data.decode("utf-8-sig").splitlines(), source_file=file.filename or "upload")
        msg = "نتيجة الاستيراد: " + result.summary()
        if result.errors:
            msg += " — أول الأخطاء: " + "؛ ".join(result.errors[:5])
        request.session["flash"] = msg
        return RedirectResponse("/admin", status_code=303)

    @app.post("/admin/import-cards", include_in_schema=False)
    async def admin_import_cards(request: Request, file: UploadFile = File(...), csrf: str = Form(""),
                                 me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        check_csrf(request, csrf)
        data = await file.read()
        result = cc.import_cards(db, data.decode("utf-8-sig").splitlines(), source_file=file.filename or "upload")
        msg = "نتيجة استيراد البطاقات: " + result.summary()
        if result.errors:
            msg += " — أول الأخطاء: " + "؛ ".join(result.errors[:5])
        request.session["flash"] = msg
        return RedirectResponse("/admin", status_code=303)

    @app.get("/admin/export.{fmt}", include_in_schema=False)
    def admin_export(fmt: str, status: str = "", me: Reviewer = Depends(current_admin),
                     db: Session = Depends(get_db)):
        rows = export_rows(db, status)
        if fmt == "jsonl":
            body = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + ("\n" if rows else "")
            return Response(body, media_type="application/x-ndjson; charset=utf-8",
                            headers={"Content-Disposition": f'attachment; filename="reviewed_{status or "all"}.jsonl"'})
        if fmt == "csv":
            buf = io.StringIO()
            buf.write("\ufeff")  # so Excel opens Arabic correctly
            cols = ["id", "topic", "region", "audience", "safety_critical", "time_sensitive", "as_of",
                    "confidence", "status", "approvals", "required_approvals", "question", "answer",
                    "final_answer", "suggested_answer", "source_urls", "reviews", "agent_notes", "images",
                    "knowledge_items"]
            w = csv.DictWriter(buf, fieldnames=cols)
            w.writeheader()
            for r in rows:
                flat = {k: r.get(k, "") for k in cols}
                flat["source_urls"] = " ".join(r["source_urls"])
                flat["reviews"] = json.dumps(r["reviews"], ensure_ascii=False)
                flat["agent_notes"] = json.dumps(r["agent_notes"], ensure_ascii=False)
                flat["images"] = json.dumps(r["images"], ensure_ascii=False)
                flat["knowledge_items"] = json.dumps(r["knowledge_items"], ensure_ascii=False)
                w.writerow(flat)
            return Response(buf.getvalue(), media_type="text/csv; charset=utf-8",
                            headers={"Content-Disposition": f'attachment; filename="reviewed_{status or "all"}.csv"'})
        raise HTTPException(404)

    @app.get("/admin/feedback.{fmt}", include_in_schema=False)
    def admin_feedback_export(fmt: str, me: Reviewer = Depends(current_admin), db: Session = Depends(get_db)):
        rows = feedback_rows(db)
        if fmt == "jsonl":
            body = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + ("\n" if rows else "")
            return Response(body, media_type="application/x-ndjson; charset=utf-8",
                            headers={"Content-Disposition": 'attachment; filename="public_feedback.jsonl"'})
        if fmt == "csv":
            buf = io.StringIO()
            buf.write("\ufeff")
            cols = ["id", "target_type", "target_id", "item_id", "kind", "reason", "status", "published", "message",
                    "suggested_text", "final_text", "source", "name", "role", "original_text", "decided_by",
                    "decision_note", "decided_at", "created_at", "payload", "votes"]
            w = csv.DictWriter(buf, fieldnames=cols)
            w.writeheader()
            for r in rows:
                flat = {k: r.get(k, "") for k in cols}
                flat["payload"] = json.dumps(r["payload"], ensure_ascii=False)
                flat["votes"] = json.dumps(r["votes"], ensure_ascii=False)
                w.writerow(flat)
            return Response(buf.getvalue(), media_type="text/csv; charset=utf-8",
                            headers={"Content-Disposition": 'attachment; filename="public_feedback.csv"'})
        raise HTTPException(404)

    # -------------------------------------------------------------------- API
    @app.get("/api/health", tags=["meta"])
    def health():
        with SessionLocal() as db:
            db.execute(select(1))
        return {"ok": True}

    @app.get("/api/entries", tags=["agents"])
    def api_list_entries(status: str = "", topic: str = "", safety_critical: bool | None = None,
                         limit: int = 50, offset: int = 0, agent: AgentKey = Depends(current_agent),
                         db: Session = Depends(get_db)):
        """List entries with their human review status (read-only)."""
        stmt = select(Entry).order_by(Entry.id)
        if topic:
            stmt = stmt.where(Entry.topic == topic)
        if safety_critical is not None:
            stmt = stmt.where(Entry.safety_critical.is_(safety_critical))
        rows = db.scalars(stmt).all()
        statuses = st.all_statuses(db)
        if status:
            rows = [e for e in rows if statuses[e.id].status == status]
        limit = max(1, min(limit, 500))
        page = rows[max(0, offset): max(0, offset) + limit]
        return {"total": len(rows), "items": [_entry_json(e, statuses[e.id]) for e in page]}

    @app.get("/api/entries/{entry_id}", tags=["agents"])
    def api_get_entry(entry_id: str, agent: AgentKey = Depends(current_agent), db: Session = Depends(get_db)):
        entry = db.get(Entry, entry_id) or _404()
        return _entry_json(entry, st.compute(entry))

    @app.get("/api/cards", tags=["agents"])
    def api_list_cards(agent: AgentKey = Depends(current_agent), db: Session = Depends(get_db)):
        """Crop cards with counts of facts and images (read-only)."""
        return {"items": [cc.card_summary(c) for c in db.scalars(select(CropCard).order_by(CropCard.id))]}

    @app.get("/api/cards/{card_id}", tags=["agents"])
    def api_get_card(card_id: str, agent: AgentKey = Depends(current_agent), db: Session = Depends(get_db)):
        """One crop card with each fact's and image's human review status."""
        card = db.get(CropCard, card_id) or _404()
        rec = cc.card_record(card)
        cst = cc.card_item_statuses(db, [card.id])
        facts = cc.facts_of(rec)
        for f in facts:
            f["review_status"] = cst.get((card.id, "fact", f["id"]), it.ItemStatus()).status
        imgs = it.images_of(rec)
        for i in imgs:
            i["review_status"] = cst.get((card.id, "image", i["id"]), it.ItemStatus()).status
        return {**cc.card_summary(card), "card": rec, "facts": facts, "images": imgs}

    class NoteIn(BaseModel):
        note: str = Field(..., min_length=1, max_length=MAX_TEXT, description="Research finding, in any language")
        sources: list[str] = Field(default_factory=list, max_length=50)
        suggested_answer: str = Field("", max_length=MAX_TEXT)
        agent_name: str = Field("", max_length=200, description="Defaults to the key's name")

    @app.post("/api/entries/{entry_id}/notes", status_code=201, tags=["agents"])
    def api_add_note(entry_id: str, body: NoteIn, agent: AgentKey = Depends(current_agent),
                     db: Session = Depends(get_db)):
        """Attach a research note to an entry. Notes are shown to reviewers but never count as a verdict."""
        entry = db.get(Entry, entry_id) or _404()
        n = AgentNote(entry_id=entry.id, agent_key_id=agent.id, agent_name=(body.agent_name.strip() or agent.name),
                      note=body.note.strip(), sources_json=json.dumps(body.sources, ensure_ascii=False),
                      suggested_answer=body.suggested_answer.strip())
        db.add(n)
        db.commit()
        return _note_json(n)

    @app.get("/api/entries/{entry_id}/notes", tags=["agents"])
    def api_list_notes(entry_id: str, agent: AgentKey = Depends(current_agent), db: Session = Depends(get_db)):
        entry = db.get(Entry, entry_id) or _404()
        return {"items": [_note_json(n) for n in sorted(entry.notes, key=lambda n: n.created_at)]}

    @app.exception_handler(HTTPException)
    async def _http_error(request: Request, exc: HTTPException):
        if request.url.path.startswith("/api/"):
            return JSONResponse({"detail": exc.detail}, status_code=exc.status_code)
        return render(request, "error.html", {"message": exc.detail, "code": exc.status_code}, exc.status_code)

    return app


def _404():
    raise HTTPException(404, "غير موجود")


def _entry_json(e: Entry, es: st.EntryStatus) -> dict:
    return {
        "id": e.id, "topic": e.topic, "region": e.region, "audience": e.audience,
        "question_syrian_dialect": e.question, "answer_msa": e.answer,
        "source_urls": json.loads(e.sources_json or "[]"), "safety_critical": e.safety_critical,
        "time_sensitive": e.time_sensitive, "as_of": e.as_of, "confidence": e.confidence,
        "review_status": es.status, "approvals": es.approvals, "required_approvals": es.required,
        "images": it.images_of(e), "knowledge_items": it.knowledge_items_of(e),
        "reference_links": it.reference_links_of(e), "source_types": sorted(it.source_types_of(e)),
    }


def _note_json(n: AgentNote) -> dict:
    return {"id": n.id, "entry_id": n.entry_id, "agent_name": n.agent_name, "note": n.note,
            "sources": json.loads(n.sources_json or "[]"), "suggested_answer": n.suggested_answer,
            "created_at": n.created_at.isoformat() if n.created_at else None}


def _safe_back(back: str) -> str:
    """Only same-site paths are followed after a form."""
    back = (back or "").strip()
    return back if back.startswith("/") and not back.startswith("//") and "\\" not in back else ""


def feedback_rows(db: Session) -> list[dict]:
    reviewers = {r.id: r.name for r in db.scalars(select(Reviewer))}
    out = []
    for f in db.scalars(select(Feedback).order_by(Feedback.id)):
        out.append({
            "id": f.id, "target_type": f.target_type, "target_id": f.target_id, "item_id": f.item_id, "kind": f.kind,
            "reason": f.reason, "message": f.message, "suggested_text": f.suggested_text, "source": f.source,
            "name": f.name, "role": f.role, "original_text": f.original_text, "status": f.status,
            "published": fbk.is_published(f, db), "final_text": f.final_text,
            "decided_by": reviewers.get(f.decided_by, ""), "decision_note": f.decision_note,
            "decided_at": f.decided_at.isoformat() if f.decided_at else None,
            "created_at": f.created_at.isoformat() if f.created_at else None,
            "payload": json.loads(f.payload_json or "{}"),
            "votes": [{"reviewer": reviewers.get(v.reviewer_id, ""), "vote": v.vote, "comment": v.comment}
                      for v in f.votes],
        })
    return out


def export_rows(db: Session, status: str = "") -> list[dict]:
    statuses = st.all_statuses(db)
    reviewers = {r.id: r for r in db.scalars(select(Reviewer))}
    notes_by: dict[str, list] = {}
    for n in db.scalars(select(AgentNote).order_by(AgentNote.created_at)):
        notes_by.setdefault(n.entry_id, []).append(_note_json(n))
    istat = it.item_statuses(db)
    out = []
    for e in db.scalars(select(Entry).order_by(Entry.id)):
        es = statuses[e.id]
        if status and es.status != status:
            continue
        counted = sorted(es.counted, key=lambda r: r.created_at)
        suggested = next((r.edited_answer for r in reversed(counted) if r.edited_answer), "")
        row = _entry_json(e, es)
        row.pop("question_syrian_dialect"), row.pop("answer_msa")
        row.update({
            "question": e.question, "answer": e.answer,
            "final_answer": e.answer if es.status == "approved" else "",
            "suggested_answer": suggested,
            "status": row.pop("review_status"),
            "required_approvals": es.required,
            "reviews": [{
                "reviewer": reviewers[r.reviewer_id].name if r.reviewer_id in reviewers else str(r.reviewer_id),
                "specialty": r.specialty, "verdict": r.verdict, "comment": r.comment,
                "edited_answer": r.edited_answer, "at": r.created_at.isoformat() if r.created_at else None,
            } for r in counted],
            "agent_notes": notes_by.get(e.id, []),
        })
        for kind, lst in (("image", row["images"]), ("knowledge", row["knowledge_items"])):
            for x in lst:
                s_ = istat.get((e.id, kind, x["id"]), it.ItemStatus())
                x["review_status"] = s_.status
                x["reviews"] = [{
                    "reviewer": reviewers[r.reviewer_id].name if r.reviewer_id in reviewers else str(r.reviewer_id),
                    "verdict": r.verdict, "comment": r.comment,
                    "at": r.created_at.isoformat() if r.created_at else None,
                } for r in s_.latest]
        out.append(row)
    return out


AUTO_IMPORT_LIST = BASE_DIR.parent / "data" / "auto_import.txt"


def _read_source(list_file: Path, spec: str) -> tuple[str, list[str]] | None:
    """A line is a path relative to review_site/, optionally followed by "|" and a fallback
    https URL on raw.githubusercontent.com (used when the host only has the review_site folder)."""
    parts = [p.strip() for p in spec.split("|")]
    path = (list_file.parent.parent / parts[0]).resolve()
    if path.exists():
        return path.name, path.read_text(encoding="utf-8-sig").splitlines()
    for url in parts[1:]:
        if not url.startswith("https://raw.githubusercontent.com/"):
            continue
        try:
            import urllib.request

            with urllib.request.urlopen(url, timeout=20) as resp:  # noqa: S310 (fixed https host)
                return url.rsplit("/", 1)[-1], resp.read().decode("utf-8-sig").splitlines()
        except Exception as exc:  # network trouble must not stop the site starting
            print(f"auto-import: could not fetch {url}: {exc}", flush=True)
    return None


def _auto_import(list_file: Path = AUTO_IMPORT_LIST):
    """Keep the live database in step with the dataset files in the repo. Each line of
    data/auto_import.txt names a Q&A or crop-card JSONL file. Imports are idempotent: unchanged
    records are left alone, and answer reviews keep counting unless a question or answer changed."""
    from .cards import import_cards

    if not list_file.exists():
        return
    for raw in list_file.read_text(encoding="utf-8").splitlines():
        spec = raw.split("#", 1)[0].strip()
        if not spec:
            continue
        got = _read_source(list_file, spec)
        if got is None:
            print(f"auto-import: {spec} not found, skipped", flush=True)
            continue
        name, lines = got
        is_cards = "crop_cards" in spec or '"sections"' in (lines[0] if lines else "")
        is_catalogue = "landscape/" in spec
        with SessionLocal() as db:
            if is_catalogue:
                result = cat.import_catalogue(db, lines, name)
            else:
                result = import_cards(db, lines, name) if is_cards else import_lines(db, lines, name)
        print(f"auto-import {name}: {result.summary()}", flush=True)


def _bootstrap_admin():
    """If BOOTSTRAP_ADMIN_CODE is set and there is no admin yet, create one with that code.
    Lets you get in on hosts without shell access. Remove the variable after first sign-in."""
    code = os.environ.get("BOOTSTRAP_ADMIN_CODE", "").strip()
    if not code:
        return
    if len(code) < 20:
        raise RuntimeError("BOOTSTRAP_ADMIN_CODE must be at least 20 characters")
    with SessionLocal() as db:
        if db.scalar(select(Reviewer).where(Reviewer.is_admin.is_(True))):
            return
        db.add(Reviewer(name=os.environ.get("BOOTSTRAP_ADMIN_NAME", "المشرف"), code_hash=hash_secret(code),
                        is_admin=True))
        db.commit()


app = None
if os.environ.get("APP_NO_AUTOCREATE") != "1":
    app = create_app()
