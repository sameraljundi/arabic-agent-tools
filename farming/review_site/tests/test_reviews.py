import json

from app.db import SessionLocal
from app.importer import import_lines
from tests.conftest import csrf_of, login, make_reviewer


def review(client, entry_id, verdict, **extra):
    token = csrf_of(client, f"/entries/{entry_id}")
    data = {"verdict": verdict, "csrf": token, "edited_answer": "", "comment": "", "specialty": ""}
    data.update(extra)
    return client.post(f"/entries/{entry_id}/review", data=data, follow_redirects=False)


def status_of(client, entry_id):
    html = client.get(f"/entries/{entry_id}").text
    for key, label in [("approved", "معتمدة"), ("needs_second", "تحتاج موافقة ثانية"),
                       ("rejected", "مرفوضة"), ("needs_edit", "تحتاج تعديل"), ("unreviewed", "بانتظار المراجعة")]:
        if f'class="st-{key}"' in html:
            return key
    raise AssertionError("no status on page")


def test_login_required(client):
    r = client.get("/entries", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/login"


def test_bad_code_rejected(client):
    token = csrf_of(client)
    r = client.post("/login", data={"code": "wrong", "csrf": token})
    assert r.status_code == 400


def test_post_without_csrf_rejected(client):
    code = make_reviewer("أ")
    r = client.post("/login", data={"code": code, "csrf": "nope"})
    assert r.status_code == 403


def test_invite_link_prefills_but_does_not_sign_in(client):
    code = make_reviewer("أ")
    r = client.get(f"/login?code={code}")
    assert code in r.text
    assert client.get("/entries", follow_redirects=False).status_code == 303


def test_pages_are_arabic_rtl(client):
    login(client, make_reviewer("أ"))
    html = client.get("/entries").text
    assert '<html lang="ar" dir="rtl">' in html
    assert "sample-002" in html or "رشيت البندورة" in html


def test_normal_entry_needs_one_approval(app, client):
    login(client, make_reviewer("أ"))
    assert status_of(client, "sample-001") == "unreviewed"
    assert review(client, "sample-001", "approve").status_code == 303
    assert status_of(client, "sample-001") == "approved"


def test_safety_critical_needs_two_different_approvals(app):
    from fastapi.testclient import TestClient
    a, b = TestClient(app), TestClient(app)
    login(a, make_reviewer("أ"))
    login(b, make_reviewer("ب", specialty="طبيب بيطري"))
    review(a, "sample-003", "approve")
    assert status_of(a, "sample-003") == "needs_second"
    review(a, "sample-003", "approve")  # same reviewer twice doesn't count twice
    assert status_of(a, "sample-003") == "needs_second"
    review(b, "sample-003", "approve")
    assert status_of(a, "sample-003") == "approved"


def test_reject_and_needs_edit_take_precedence(app):
    from fastapi.testclient import TestClient
    a, b = TestClient(app), TestClient(app)
    login(a, make_reviewer("أ"))
    login(b, make_reviewer("ب"))
    review(a, "sample-004", "approve")
    review(b, "sample-004", "needs_edit", comment="الكمية ناقصة")
    assert status_of(a, "sample-004") == "needs_edit"
    review(b, "sample-004", "reject", comment="خطأ")
    assert status_of(a, "sample-004") == "rejected"
    review(b, "sample-004", "approve")  # changed mind: newest verdict counts
    assert status_of(a, "sample-004") == "approved"


def test_needs_edit_requires_text(client):
    login(client, make_reviewer("أ"))
    r = review(client, "sample-001", "needs_edit")
    assert r.status_code == 400


def test_edited_answer_and_specialty_saved(client):
    login(client, make_reviewer("أ", specialty=""))
    review(client, "sample-001", "needs_edit", edited_answer="جواب أفضل", specialty="وقاية نبات")
    html = client.get("/entries/sample-001").text
    assert "جواب أفضل" in html and "وقاية نبات" in html


def test_changed_content_makes_old_reviews_stale(app, client):
    login(client, make_reviewer("أ"))
    review(client, "sample-001", "approve")
    assert status_of(client, "sample-001") == "approved"
    with SessionLocal() as db:
        import_lines(db, [json.dumps({"id": "sample-001", "question_syrian_dialect": "سؤال جديد",
                                      "answer_msa": "جواب جديد"}, ensure_ascii=False)])
    assert status_of(client, "sample-001") == "unreviewed"
    assert "على نسخة أقدم" in client.get("/entries/sample-001").text


def test_filters(client):
    login(client, make_reviewer("أ"))
    review(client, "sample-001", "approve")
    html = client.get("/entries?safety=yes").text
    assert "sample-002" in html and "sample-001" not in html
    html = client.get("/entries?mine=todo").text
    assert "sample-001" not in html and "sample-004" in html
    html = client.get("/entries?status=approved").text
    assert "sample-001" in html and "sample-004" not in html


def test_dashboard_counts(client):
    login(client, make_reviewer("أ"))
    review(client, "sample-001", "approve")
    html = client.get("/dashboard").text
    assert "لوحة المتابعة" in html
    assert '<b class="st-approved">1</b>' in html
    assert '<b class="st-unreviewed">3</b>' in html


def test_admin_pages_need_admin(client):
    login(client, make_reviewer("أ"))
    assert client.get("/admin").status_code == 403
    assert client.get("/admin/export.jsonl").status_code == 403
