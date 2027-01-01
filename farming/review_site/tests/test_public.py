"""Open pages: browsing without a login, one-tap confirm, corrections, spam guards, the reviewer
queue and the rule that nothing is shown publicly before a reviewer accepts it."""
import json
import re
import time

import pytest

from app import feedback as fbk
from app import public
from app.catalogue import import_catalogue, item_id
from app.db import SessionLocal
from app.models import CatalogueItem, Feedback

from .conftest import csrf_of, login, make_reviewer
from .test_cards import CARD, LOCAL_FACT, _import

DATASET = {"name": "Test wheat dataset", "url": "https://example.org/wheat", "publisher": "FAO",
           "category": "crop_statistics", "contents": "Yearly wheat area by governorate.", "license": "CC BY 4.0",
           "commercial_reuse": "yes", "redistribution": "yes", "syria_relevance": "high"}
ORG = {"name": "Test farmers group", "type": "Syrian NGO", "country_base": "Idlib",
       "what_they_do_in_syrian_farming": "Seed distribution.", "website": "https://example.org/org"}
REF = {"name": "Pesticide law", "url": "https://example.org/law", "publisher": "MoAAR", "topic": "pesticides",
       "reviewer_check": "Registered products only.", "access": "open", "license": "n/a", "languages": "ar",
       "source_page": "https://example.org/law"}


@pytest.fixture(autouse=True)
def _fast(monkeypatch):
    fbk.limiter.reset()
    monkeypatch.setattr(public, "MIN_SECONDS", 0)
    yield
    fbk.limiter.reset()


def form_of(client, path):
    html = client.get(path).text
    csrf = re.search(r'name="csrf" value="([^"]+)"', html)
    t = re.search(r'name="t" value="([^"]+)"', html)
    assert csrf and t, f"no form on {path}"
    return {"csrf": csrf.group(1), "t": t.group(1), "website": ""}


def feedback_rows():
    with SessionLocal() as db:
        return db.query(Feedback).order_by(Feedback.id).all()


def test_public_pages_open_without_login(app, client):
    _import()
    with SessionLocal() as db:
        import_catalogue(db, [json.dumps(x) for x in (DATASET, ORG, REF)], "t.jsonl")
    ds = item_id("dataset", DATASET["name"])
    for path in ["/", "/q", "/q/sample-001", "/q/sample-001/fix", "/crops", "/crops/cc-test",
                 f"/crops/cc-test/fix?fact={LOCAL_FACT}", "/data", "/data?kind=organisation", "/data?kind=reference",
                 f"/data/{ds}", f"/data/{ds}/fix", f"/data/{ds}/fix?mode=comment", "/data/new", "/about", "/guides",
                 "/photos", "/thanks"]:
        r = client.get(path)
        assert r.status_code == 200, path
        assert '<html lang="ar" dir="rtl">' in r.text
    # reviewer tools still need a sign-in
    for path in ["/entries", "/queue", "/cards", "/dashboard", "/admin"]:
        assert client.get(path, follow_redirects=False).status_code == 303, path


def test_search_is_loose_about_arabic_spelling(app, client):
    html = client.get("/q?q=البندوره").text  # taa marbuta written as haa
    assert "sample-002" in html


def test_safety_label_on_public_page(app, client):
    html = client.get("/q/sample-002").text
    assert "يتعلق بالسلامة" in html and "لم يراجعه مختص بعد" in html


def test_one_tap_confirm_counts_once_and_waits_for_reviewer(app, client):
    data = form_of(client, "/q/sample-001")
    r = client.post("/q/sample-001/confirm", data=data, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].startswith("/thanks?fb=")
    assert "سجّلنا تأكيدك" in client.get("/q/sample-001").text
    r = client.post("/q/sample-001/confirm", data=form_of(client, "/q/sample-002"), follow_redirects=False)
    assert "again=1" in r.headers["location"]
    rows = feedback_rows()
    assert len(rows) == 1 and rows[0].kind == "confirm" and rows[0].status == "pending"
    # not shown publicly until accepted
    assert "أكّد صحته" not in client.get("/q/sample-001").text


def test_role_can_be_added_after_confirm(app, client):
    r = client.post("/q/sample-001/confirm", data=form_of(client, "/q/sample-001"), follow_redirects=False)
    fb = int(r.headers["location"].split("=")[1])
    token = csrf_of(client, r.headers["location"])
    client.post(f"/thanks/{fb}/role", data={"csrf": token, "role": "farmer"})
    assert feedback_rows()[0].role == "farmer"
    # another browser can't change it
    other = type(client)(app)
    token2 = csrf_of(other, "/login")
    assert other.post(f"/thanks/{fb}/role", data={"csrf": token2, "role": "vet"}).status_code == 404


def test_correction_needs_text_and_keeps_input(app, client):
    data = form_of(client, "/q/sample-001/fix")
    r = client.post("/q/sample-001/fix", data={**data, "reason": "wrong", "person": "سامر"})
    assert r.status_code == 400 and "يكفي سطر واحد" in r.text and "سامر" in r.text
    assert feedback_rows() == []


def test_correction_flow_accept_publishes_corrected_answer(app, client):
    data = form_of(client, "/q/sample-001/fix")
    r = client.post("/q/sample-001/fix", data={**data, "reason": "amount", "message": "الموعد متأخر",
                                               "suggested_text": "الجواب الصحيح للاختبار", "role": "agronomist",
                                               "person": "سامر", "source": "خبرتي"}, follow_redirects=False)
    assert r.status_code == 303
    fb = feedback_rows()[0]
    assert (fb.kind, fb.reason, fb.name, fb.role, fb.status) == ("correction", "amount", "سامر", "agronomist", "pending")
    assert "الجواب الصحيح للاختبار" not in client.get("/q/sample-001").text

    reviewer = type(client)(app)
    login(reviewer, make_reviewer("مراجع"))
    q = reviewer.get("/queue").text
    assert "الموعد متأخر" in q and "سامر" in q
    token = csrf_of(reviewer, "/queue")
    reviewer.post(f"/queue/{fb.id}/decide", data={"csrf": token, "action": "accept",
                                                  "final_text": "الجواب المصحّح بعد المراجعة"})
    html = client.get("/q/sample-001").text
    assert "الجواب المصحّح بعد المراجعة" in html and "صُحّح بعد مراجعة مختص" in html
    assert "سامر" not in html  # names stay with reviewers


def test_safety_critical_correction_needs_second_reviewer(app, client):
    data = form_of(client, "/q/sample-002/fix")
    client.post("/q/sample-002/fix", data={**data, "message": "فترة الأمان أطول", "suggested_text": "نص آمن للاختبار"})
    fb = feedback_rows()[0]
    a = type(client)(app)
    login(a, make_reviewer("أ"))
    a.post(f"/queue/{fb.id}/decide", data={"csrf": csrf_of(a, "/queue"), "action": "accept", "final_text": "نص آمن للاختبار"})
    assert "نص آمن للاختبار" not in client.get("/q/sample-002").text
    # the same reviewer agreeing doesn't count
    a.post(f"/queue/{fb.id}/vote", data={"csrf": csrf_of(a, "/queue"), "vote": "agree"})
    assert "نص آمن للاختبار" not in client.get("/q/sample-002").text
    b = type(client)(app)
    login(b, make_reviewer("ب"))
    b.post(f"/queue/{fb.id}/vote", data={"csrf": csrf_of(b, "/queue"), "vote": "agree"})
    assert "نص آمن للاختبار" in client.get("/q/sample-002").text


def test_rejected_feedback_never_shows(app, client):
    data = form_of(client, "/q/sample-001/fix")
    client.post("/q/sample-001/fix", data={**data, "message": "سبام", "suggested_text": "رابط دعائي"})
    fb = feedback_rows()[0]
    r = type(client)(app)
    login(r, make_reviewer("أ"))
    r.post(f"/queue/{fb.id}/decide", data={"csrf": csrf_of(r, "/queue"), "action": "reject", "note": "spam"})
    assert feedback_rows()[0].status == "rejected"
    assert "رابط دعائي" not in client.get("/q/sample-001").text


def test_honeypot_and_too_fast_are_dropped_quietly(app, client, monkeypatch):
    data = form_of(client, "/q/sample-001/fix")
    r = client.post("/q/sample-001/fix", data={**data, "website": "http://spam", "message": "x"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/thanks"
    monkeypatch.setattr(public, "MIN_SECONDS", 30)
    data = form_of(client, "/q/sample-001/fix")
    r = client.post("/q/sample-001/fix", data={**data, "message": "سريع جداً"}, follow_redirects=False)
    assert r.headers["location"] == "/thanks"
    assert feedback_rows() == []


def test_bad_form_token_and_missing_csrf_rejected(app, client):
    data = form_of(client, "/q/sample-001/fix")
    assert client.post("/q/sample-001/fix", data={**data, "t": "forged", "message": "x"}).status_code == 400
    assert client.post("/q/sample-001/fix", data={**data, "csrf": "nope", "message": "x"}).status_code == 403


def test_too_many_links_refused(app, client):
    data = form_of(client, "/q/sample-001/fix")
    msg = " ".join(f"https://spam{i}.example" for i in range(5))
    r = client.post("/q/sample-001/fix", data={**data, "message": msg})
    assert r.status_code == 400 and feedback_rows() == []


def test_rate_limit(app, client):
    for i in range(6):
        data = form_of(client, "/q/sample-001/fix")
        assert client.post("/q/sample-001/fix", data={**data, "message": f"رسالة {i}"},
                           follow_redirects=False).status_code == 303
    data = form_of(client, "/q/sample-001/fix")
    r = client.post("/q/sample-001/fix", data={**data, "message": "السابعة"})
    assert r.status_code == 429 and len(feedback_rows()) == 6


def test_card_fact_confirm_and_correction(app, client):
    _import()
    data = form_of(client, "/crops/cc-test")
    r = client.post("/crops/cc-test/confirm", data={**data, "fact": LOCAL_FACT}, follow_redirects=False)
    assert r.status_code == 303
    data = form_of(client, f"/crops/cc-test/fix?fact={LOCAL_FACT}")
    client.post(f"/crops/cc-test/fix?fact={LOCAL_FACT}", data={**data, "suggested_text": "معلومة مصححة للبطاقة"})
    rows = feedback_rows()
    assert [(f.kind, f.item_id) for f in rows] == [("confirm", LOCAL_FACT), ("correction", LOCAL_FACT)]
    r = type(client)(app)
    login(r, make_reviewer("أ"))
    r.post(f"/queue/{rows[1].id}/decide", data={"csrf": csrf_of(r, "/queue"), "action": "accept",
                                                "final_text": "معلومة مصححة للبطاقة"})
    assert "معلومة مصححة للبطاقة" in client.get("/crops/cc-test").text


def test_dataset_comment_correction_and_new_suggestion(app, client):
    with SessionLocal() as db:
        import_catalogue(db, [json.dumps(DATASET)], "d.jsonl")
    ds = item_id("dataset", DATASET["name"])
    data = form_of(client, f"/data/{ds}/fix?mode=comment")
    client.post(f"/data/{ds}/fix?mode=comment", data={**data, "message": "صار متاحاً بالعربية"})
    data = form_of(client, f"/data/{ds}/fix")
    client.post(f"/data/{ds}/fix", data={**data, "reason": "link", "suggested_text": "https://example.org/new"})
    data = form_of(client, "/data/new")
    r = client.post("/data/new", data={**data, "kind": "dataset", "name": "Syrian olive yields",
                                       "url": "https://example.org/olive", "description": "Olive yields by year",
                                       "person": "ليلى", "role": "researcher"}, follow_redirects=False)
    assert r.status_code == 303
    rows = feedback_rows()
    assert [f.kind for f in rows] == ["comment", "correction", "suggestion"]
    assert rows[2].name == "ليلى"  # the dataset's name didn't leak into the person's name
    assert "Syrian olive yields" not in client.get("/data").text

    rv = type(client)(app)
    login(rv, make_reviewer("أ"))
    for f in rows:
        rv.post(f"/queue/{f.id}/decide", data={"csrf": csrf_of(rv, "/queue"), "action": "accept",
                                               "final_text": f.suggested_text or f.message})
    page = client.get(f"/data/{ds}").text
    assert "صار متاحاً بالعربية" in page and "https://example.org/new" in page
    listing = client.get("/data").text
    assert "Syrian olive yields" in listing and "اقترحه زائر وقبله مراجع" in listing
    with SessionLocal() as db:
        assert db.get(CatalogueItem, item_id("dataset", "Syrian olive yields")).community


def test_suggestion_needs_name_and_link(app, client):
    data = form_of(client, "/data/new")
    r = client.post("/data/new", data={**data, "name": "X", "url": "javascript:alert(1)"})
    assert r.status_code == 400 and feedback_rows() == []


def test_accept_all_confirms_and_export(app, client):
    client.post("/q/sample-001/confirm", data=form_of(client, "/q/sample-001"))
    client.post("/q/sample-004/confirm", data=form_of(client, "/q/sample-004"))
    admin = type(client)(app)
    login(admin, make_reviewer("مشرف", admin=True))
    admin.post("/queue/confirms/accept-all", data={"csrf": csrf_of(admin, "/queue")})
    assert all(f.status == "accepted" for f in feedback_rows())
    assert "أكّد صحته 1" in client.get("/q/sample-001").text
    lines = admin.get("/admin/feedback.jsonl").text.strip().splitlines()
    assert len(lines) == 2 and json.loads(lines[0])["published"] is True
    assert admin.get("/admin/feedback.csv").text.startswith("\ufeffid,")


def test_reviewer_decisions_need_login(app, client):
    client.post("/q/sample-001/confirm", data=form_of(client, "/q/sample-001"))
    fb = feedback_rows()[0]
    token = csrf_of(client, "/login")
    r = client.post(f"/queue/{fb.id}/decide", data={"csrf": token, "action": "accept"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/login"
    assert feedback_rows()[0].status == "pending"


def test_safe_back_only_same_site(app, client):
    from app.main import _safe_back
    assert _safe_back("/queue?x=1") == "/queue?x=1"
    assert _safe_back("//evil.example") == "" and _safe_back("https://evil.example") == ""
