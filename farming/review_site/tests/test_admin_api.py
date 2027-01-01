import csv
import io
import json
import re

from fastapi.testclient import TestClient

from tests.conftest import csrf_of, login, make_agent_key, make_reviewer
from tests.test_reviews import review


def test_admin_invites_reviewer_who_can_sign_in(app):
    admin = TestClient(app)
    login(admin, make_reviewer("المشرف", admin=True))
    token = csrf_of(admin, "/admin")
    html = admin.post("/admin/reviewers", data={"name": "د. أحمد", "specialty": "طبيب بيطري", "csrf": token}).text
    code = re.search(r"/login\?code=([A-Za-z0-9_\-]+)", html).group(1)
    assert code not in admin.get("/admin").text  # shown once only
    rev = TestClient(app)
    login(rev, code)
    assert "الأسئلة" in rev.get("/entries").text


def test_codes_are_stored_hashed(app):
    from sqlalchemy import select
    from app.db import SessionLocal
    from app.models import Reviewer
    code = make_reviewer("أ")
    with SessionLocal() as db:
        stored = db.scalars(select(Reviewer.code_hash)).all()
    assert code not in stored and all(len(h) == 64 for h in stored)


def test_deactivated_reviewer_loses_access(app):
    admin, rev = TestClient(app), TestClient(app)
    login(admin, make_reviewer("المشرف", admin=True))
    login(rev, make_reviewer("أ"))
    token = csrf_of(admin, "/admin")
    admin.post("/admin/reviewers/2/toggle", data={"csrf": token})
    assert rev.get("/entries", follow_redirects=False).status_code == 303


def test_admin_upload_import(app):
    admin = TestClient(app)
    login(admin, make_reviewer("المشرف", admin=True))
    token = csrf_of(admin, "/admin")
    content = "\n".join(json.dumps(x, ensure_ascii=False) for x in [
        {"question": "سؤال قديم", "answer": "جواب قديم", "category": "خضار"},
        {"id": "sample-001", "question_syrian_dialect": "x", "answer_msa": "y"},
    ]).encode("utf-8")
    html = admin.post("/admin/import", data={"csrf": token},
                      files={"file": ("v1.jsonl", content, "application/json")}).text
    assert "created=1" in html and "updated=1" in html


def test_exports(app):
    admin = TestClient(app)
    login(admin, make_reviewer("المشرف", admin=True))
    review(admin, "sample-001", "approve", comment="صحيح")
    rows = [json.loads(l) for l in admin.get("/admin/export.jsonl?status=approved").text.splitlines()]
    assert [r["id"] for r in rows] == ["sample-001"]
    assert rows[0]["final_answer"] == rows[0]["answer"]
    assert rows[0]["reviews"][0]["comment"] == "صحيح"
    all_rows = admin.get("/admin/export.jsonl").text.splitlines()
    assert len(all_rows) == 4
    text = admin.get("/admin/export.csv").text.lstrip("\ufeff")
    parsed = list(csv.DictReader(io.StringIO(text)))
    assert len(parsed) == 4 and {"id", "status", "question", "answer"} <= set(parsed[0])


def test_agent_api_requires_key(client):
    assert client.get("/api/entries").status_code == 401
    assert client.post("/api/entries/sample-001/notes", json={"note": "x"},
                       headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_agent_notes_are_separate_from_verdicts(app):
    key = make_agent_key()
    api = TestClient(app)
    h = {"Authorization": f"Bearer {key}"}
    listing = api.get("/api/entries?safety_critical=true", headers=h).json()
    assert listing["total"] == 2
    r = api.post("/api/entries/sample-002/notes", headers=h,
                 json={"note": "فترة الأمان تختلف حسب المادة الفعالة", "sources": ["https://example.org/x"],
                       "suggested_answer": "جواب مقترح"})
    assert r.status_code == 201 and r.json()["agent_name"] == "agent-1"
    assert api.get("/api/entries/sample-002/notes", headers=h).json()["items"][0]["note"].startswith("فترة")
    entry = api.get("/api/entries/sample-002", headers=h).json()
    assert entry["review_status"] == "unreviewed" and entry["approvals"] == 0
    # reviewers see the note, labelled as automated
    rev = TestClient(app)
    login(rev, make_reviewer("أ"))
    html = rev.get("/entries/sample-002").text
    assert "ملاحظات بحثية آلية" in html and "فترة الأمان" in html
    assert api.post("/api/entries/nope/notes", headers=h, json={"note": "x"}).status_code == 404


def test_revoked_agent_key(app):
    key = make_agent_key("agent-x")
    admin = TestClient(app)
    login(admin, make_reviewer("المشرف", admin=True))
    token = csrf_of(admin, "/admin")
    admin.post("/admin/agent-keys/1/revoke", data={"csrf": token})
    assert TestClient(app).get("/api/entries", headers={"Authorization": f"Bearer {key}"}).status_code == 401


def test_bootstrap_admin(tmp_path, monkeypatch):
    import os
    from app.db import Base, init_engine
    from app.main import create_app
    if os.environ.get("TEST_DATABASE_URL"):
        Base.metadata.drop_all(init_engine(os.environ["TEST_DATABASE_URL"]))
    monkeypatch.setenv("BOOTSTRAP_ADMIN_CODE", "bootstrap-code-abcdefghijklmnop")
    app = create_app(os.environ.get("TEST_DATABASE_URL") or f"sqlite:///{tmp_path}/boot.db")
    c = TestClient(app)
    login(c, "bootstrap-code-abcdefghijklmnop")
    assert c.get("/admin").status_code == 200


def test_health(client):
    assert client.get("/api/health").json() == {"ok": True}
