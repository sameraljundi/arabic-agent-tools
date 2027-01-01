"""Crop cards: import, per-fact and per-image review, filters, links to Q&A entries."""
import json

from app.cards import card_item_statuses, fact_id, facts_of, import_cards
from app.db import SessionLocal

from .conftest import csrf_of, login, make_agent_key, make_reviewer

CARD = {
    "id": "cc-test", "crop_ar": "القمح", "crop_en": "Wheat", "category": "cereal",
    "summary_syrian": "القمح بينزرع بالخريف.",
    "sections": {
        "planting_time": [{"t": "أفضل موعد للزراعة من 15 تشرين الثاني.", "src": ["s1"], "conf": "high",
                           "source_types": ["syria_official"], "review": False}],
        "local_knowledge": [{"t": "بعض المزارعين بيزرعوا بعد أول شتوة.", "src": [], "conf": "low",
                             "source_types": ["local_farmer_knowledge"], "review": True}],
    },
    "related_qa_ids": ["sample-001"],
    "images": [{"kind": "field_photo", "image_url": "https://inaturalist-open-data.s3.amazonaws.com/photos/1/medium.jpg",
                "image_page_url": "https://www.inaturalist.org/observations/1", "license": "CC BY 4.0",
                "creator": "Test", "lat": 34.8, "lon": 36.0, "place_name": "صافيتا", "country": "SY",
                "location_badge": "from_syria", "gbif_id": "123"}],
    "sources": [{"id": "s1", "url": "https://example.org/s1", "title": "Source one", "type": "syria_official"}],
    "needs_reviewer_check": True, "status": "draft_needs_agronomist_review",
}
LOCAL_FACT = fact_id("local_knowledge", CARD["sections"]["local_knowledge"][0]["t"])


def _import(card=CARD):
    with SessionLocal() as db:
        return import_cards(db, [json.dumps(card, ensure_ascii=False)], "cards.jsonl")


def card_review(client, item_type, item_id, verdict, comment=""):
    token = csrf_of(client, "/cards/cc-test")
    return client.post(f"/cards/cc-test/items/{item_type}/{item_id}/review",
                       data={"verdict": verdict, "comment": comment, "csrf": token}, follow_redirects=False)


def test_import_and_reimport(app):
    assert _import().created == 1
    assert _import().unchanged == 1
    changed = json.loads(json.dumps(CARD))
    changed["summary_syrian"] = "نص جديد"
    assert _import(changed).updated == 1
    assert facts_of(CARD)[0]["sources"][0]["url"] == "https://example.org/s1"


def test_card_page_filters_and_links(client):
    _import()
    login(client, make_reviewer())
    html = client.get("/cards").text
    assert "القمح" in html and "خبرة مزارعين محلية" in html
    assert "القمح" in client.get("/cards?source_type=local_farmer_knowledge").text
    assert "لا توجد بطاقات" in client.get("/cards?source_type=intl_org").text
    page = client.get("/cards/cc-test").text
    assert "أفضل موعد" in page and "بعض المزارعين" in page and "من سوريا" in page
    assert "/entries/sample-001" in page and "Source one" in page
    flagged = client.get("/cards/cc-test?review=flagged").text
    assert "بعض المزارعين" in flagged and "أفضل موعد" not in flagged
    only_local = client.get("/cards/cc-test?source_type=local_farmer_knowledge").text
    assert "أفضل موعد" not in only_local
    assert "/cards/cc-test" in client.get("/entries/sample-001").text  # related card beside the entry


def test_fact_and_image_verdicts(client):
    _import()
    login(client, make_reviewer())
    assert card_review(client, "fact", LOCAL_FACT, "reject").status_code == 400  # reason needed
    assert card_review(client, "fact", LOCAL_FACT, "reject", "غير دقيق").status_code == 303
    assert card_review(client, "image", "123", "approve").status_code == 303
    assert card_review(client, "fact", "nope", "approve").status_code == 404
    with SessionLocal() as db:
        st = card_item_statuses(db)
        assert st[("cc-test", "fact", LOCAL_FACT)].status == "rejected"
        assert st[("cc-test", "image", "123")].status == "approved"


def test_edited_fact_gets_new_id(app):
    edited = json.loads(json.dumps(CARD))
    edited["sections"]["local_knowledge"][0]["t"] += " (معدّل)"
    assert facts_of(edited)[1]["id"] != LOCAL_FACT


def test_admin_upload_and_api(client):
    login(client, make_reviewer("مشرف", admin=True))
    token = csrf_of(client, "/admin")
    r = client.post("/admin/import-cards", data={"csrf": token},
                    files={"file": ("cards.jsonl", json.dumps(CARD, ensure_ascii=False).encode("utf-8"))},
                    follow_redirects=False)
    assert r.status_code == 303
    key = make_agent_key()
    h = {"Authorization": f"Bearer {key}"}
    assert client.get("/api/cards", headers=h).json()["items"][0]["id"] == "cc-test"
    data = client.get("/api/cards/cc-test", headers=h).json()
    assert {f["review_status"] for f in data["facts"]} == {"unreviewed"} and data["images"][0]["id"] == "123"


def test_auto_import_list(app, tmp_path):
    from app.main import _auto_import
    from app.models import CropCard, Entry

    root = tmp_path / "site"
    (root / "data").mkdir(parents=True)
    (tmp_path / "cards").mkdir()
    (tmp_path / "cards" / "crop_cards_x.jsonl").write_text(json.dumps(CARD, ensure_ascii=False) + "\n", encoding="utf-8")
    qa = {"id": "auto-1", "question_syrian_dialect": "س", "answer_msa": "ج"}
    (tmp_path / "qa.jsonl").write_text(json.dumps(qa, ensure_ascii=False) + "\n", encoding="utf-8")
    lst = root / "data" / "auto_import.txt"
    lst.write_text("# comment\n../qa.jsonl\n../cards/crop_cards_x.jsonl\n../missing.jsonl\n", encoding="utf-8")
    _auto_import(lst)
    _auto_import(lst)  # idempotent
    with SessionLocal() as db:
        assert db.get(Entry, "auto-1") is not None and db.get(CropCard, "cc-test") is not None
