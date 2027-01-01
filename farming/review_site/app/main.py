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
from .importer import extra_fields, import_lines
from .models import AgentKey, AgentNote, Entry, Review, Reviewer, now

BASE_DIR = Path(__file__).resolve().parent
PAGE_SIZE = 20
MAX_TEXT = 20_000


def create_app(database_url: str | None = None) -> FastAPI:
    production = os.environ.get("APP_ENV", "").lower() == "production"
    if production and not (database_url or os.environ.get("DATABASE_URL")):
        raise RuntimeError("DATABASE_URL must be set when APP_ENV=production")
    init_engine(database_url)
    _bootstrap_admin()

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
    )
    templates.env.filters["dt"] = lambda d: d.strftime("%Y-%m-%d %H:%M") if d else ""

    def render(request: Request, name: str, ctx: dict | None = None, status_code: int = 200):
        ctx = dict(ctx or {})
        ctx.setdefault("me", None)
        ctx["csrf"] = csrf_token(request)
        return templates.TemplateResponse(request, name, ctx, status_code=status_code)

    @app.exception_handler(LoginRequired)
    async def _login_required(request: Request, exc: LoginRequired):
        return RedirectResponse("/login", status_code=303)

    # ---------------------------------------------------------------- sign-in
    @app.get("/", include_in_schema=False)
    def home(request: Request):
        return RedirectResponse("/entries" if request.session.get("reviewer_id") else "/login", 303)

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
        return RedirectResponse("/login", status_code=303)

    # ---------------------------------------------------------------- entries
    @app.get("/entries", response_class=HTMLResponse, include_in_schema=False)
    def entries(request: Request, topic: str = "", safety: str = "", status: str = "", mine: str = "",
                q: str = "", page: int = 1, me: Reviewer = Depends(current_reviewer),
                db: Session = Depends(get_db)):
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
        total = len(rows)
        pages = max(1, math.ceil(total / PAGE_SIZE))
        page = min(max(1, page), pages)
        shown = rows[(page - 1) * PAGE_SIZE: page * PAGE_SIZE]
        topics = sorted({t for (t,) in db.execute(select(Entry.topic).distinct()) if t})
        filters = dict(topic=topic, safety=safety, status=status, mine=mine, q=q)
        return render(request, "entries.html", dict(
            me=me, entries=shown, statuses=statuses, my_reviewed=my_reviewed, topics=topics,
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
        return render(request, "entry.html", dict(
            me=me, entry=entry, es=es, mine=mine, history=history,
            sources=json.loads(entry.sources_json or "[]"),
            extras=extra_fields(entry.raw_json),
            notes=sorted(entry.notes, key=lambda n: n.created_at, reverse=True),
            note_sources=lambda n: json.loads(n.sources_json or "[]"),
            saved=bool(saved), next_id=next_id,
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

    def _next_todo(db: Session, me: Reviewer, after_id: str) -> str | None:
        reviewed = {r.entry_id for r in db.scalars(select(Review).where(Review.reviewer_id == me.id))}
        ids = db.scalars(select(Entry.id).order_by(Entry.safety_critical.desc(), Entry.id)).all()
        todo = [i for i in ids if i not in reviewed and i != after_id]
        return todo[0] if todo else None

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
        return render(request, "dashboard.html", dict(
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
                    "final_answer", "suggested_answer", "source_urls", "reviews", "agent_notes"]
            w = csv.DictWriter(buf, fieldnames=cols)
            w.writeheader()
            for r in rows:
                flat = {k: r.get(k, "") for k in cols}
                flat["source_urls"] = " ".join(r["source_urls"])
                flat["reviews"] = json.dumps(r["reviews"], ensure_ascii=False)
                flat["agent_notes"] = json.dumps(r["agent_notes"], ensure_ascii=False)
                w.writerow(flat)
            return Response(buf.getvalue(), media_type="text/csv; charset=utf-8",
                            headers={"Content-Disposition": f'attachment; filename="reviewed_{status or "all"}.csv"'})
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
    }


def _note_json(n: AgentNote) -> dict:
    return {"id": n.id, "entry_id": n.entry_id, "agent_name": n.agent_name, "note": n.note,
            "sources": json.loads(n.sources_json or "[]"), "suggested_answer": n.suggested_answer,
            "created_at": n.created_at.isoformat() if n.created_at else None}


def export_rows(db: Session, status: str = "") -> list[dict]:
    statuses = st.all_statuses(db)
    reviewers = {r.id: r for r in db.scalars(select(Reviewer))}
    notes_by: dict[str, list] = {}
    for n in db.scalars(select(AgentNote).order_by(AgentNote.created_at)):
        notes_by.setdefault(n.entry_id, []).append(_note_json(n))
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
        out.append(row)
    return out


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
