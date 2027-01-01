"""Images and other reviewable items: shown with credit and location, judged on their own."""
import json

from app.db import SessionLocal
from app.importer import import_lines
from app.items import images_of, item_statuses, source_types_of
from app.models import Entry, Review

from .conftest import csrf_of, login, make_agent_key, make_reviewer

IMG = {
    "image_id": "gbif-4535741763-355043149",
    "image_url": "https://inaturalist-open-data.s3.amazonaws.com/photos/355043149/medium.jpeg",
    "original_url": "https://inaturalist-open-data.s3.amazonaws.com/photos/355043149/original.jpeg",
    "shows": "Sunn pest adult (Eurygaster integriceps)",
    "shows_ar": "حشرة السونة البالغة",
    "scientific_name": "Eurygaster integriceps",
    "image_page_url": "https://www.inaturalist.org/observations/201158450",
    "license": "CC BY-NC 4.0",
    "license_url": "https://creativecommons.org/licenses/by-nc/4.0/",
    "commercial_use_allowed": False,
    "derivatives_allowed": True,
    "creator": "Ali Ali",
    "attribution": "© Ali Ali, CC BY-NC 4.0, via iNaturalist",
    "kind": "field_photo", "lat": 34.84318, "lon": 36.094303, "coordinate_uncertainty_m": 308, "country": "SY",
    "region": "Tartus", "place_name": "Safita", "location_badge": "from_syria",
    "location_source": "iNaturalist observation coordinates (via GBIF)", "date_taken": "2024-03-03",
    "gbif_id": "4535741763",
    "needs_reviewer_check": True,
    "reviewer_note": "Check the species: Eurygaster species look alike.",
}
RECORD = {
    "id": "img-001", "topic": "آفات القمح", "question_syrian_dialect": "شو هالحشرة؟",
    "answer_msa": "هذه حشرة السونة.", "source_urls": ["https://example.org/a"],
    "images": [IMG, {"image_id": "bad", "image_url": "javascript:alert(1)"}],
    "knowledge_items": [{"item_id": "k1", "text": "المزارعين بيقولوا بتكتر بعد شتوة دافية",
                         "source_type": "local_farmer_knowledge", "needs_reviewer_check": True}],
    "reference_links": [{"title": "Crop card: wheat", "url": "https://example.org/wheat", "kind": "crop_card"}],
}


def _add_record(record=RECORD):
    with SessionLocal() as db:
        return import_lines(db, [json.dumps(record, ensure_ascii=False)], "v3.jsonl")


def item_review(client, entry_id, item_type, item_id, verdict, comment=""):
    token = csrf_of(client, f"/entries/{entry_id}")
    return client.post(f"/entries/{entry_id}/items/{item_type}/{item_id}/review",
                       data={"verdict": verdict, "comment": comment, "csrf": token}, follow_redirects=False)


def test_images_parsed_and_unsafe_urls_dropped(app):
    _add_record()
    with SessionLocal() as db:
        e = db.get(Entry, "img-001")
        imgs = images_of(e)
        assert [i["id"] for i in imgs] == ["gbif-4535741763-355043149"]
        assert imgs[0]["location_status"] == "syria" and imgs[0]["location_label"] == "من سوريا"
        assert imgs[0]["record_url"] == "https://www.gbif.org/occurrence/4535741763"
        assert source_types_of(e) == {"published_source", "local_farmer_knowledge", "image"}


def test_entry_page_shows_image_credit_location_and_refs(client):
    _add_record()
    login(client, make_reviewer())
    html = client.get("/entries/img-001").text
    assert IMG["image_url"] in html
    assert "Ali Ali" in html and "CC BY-NC 4.0" in html
    assert "من سوريا" in html and "Safita" in html and "34.84318" in html
    assert "غير مسموح للاستخدام التجاري" in html
    assert "Eurygaster species look alike" in html
    assert "javascript:alert" not in html
    assert "https://www.gbif.org/occurrence/4535741763" in html
    assert "Crop card: wheat" in html and "خبرة مزارعين محلية" in html
    # handled keys are not dumped again under "extra info"
    assert "reference_links" not in html


def test_image_verdict_is_separate_from_answer(client):
    _add_record()
    login(client, make_reviewer())
    iid = IMG["image_id"]
    assert item_review(client, "img-001", "image", iid, "reject").status_code == 400  # reason needed
    assert item_review(client, "img-001", "image", iid, "flag", "ليست السونة").status_code == 303
    assert item_review(client, "img-001", "image", iid, "approve").status_code == 303  # newest counts
    with SessionLocal() as db:
        s = item_statuses(db)[("img-001", "image", iid)]
        assert s.status == "approved" and len(s.latest) == 1
        assert db.query(Review).filter_by(entry_id="img-001").count() == 0  # answer untouched
    assert item_review(client, "img-001", "image", "nope", "approve").status_code == 404
    assert item_review(client, "img-001", "video", iid, "approve").status_code == 404


def test_reject_by_one_reviewer_wins(client, app):
    _add_record()
    a, b = make_reviewer("أ"), make_reviewer("ب")
    login(client, a)
    item_review(client, "img-001", "knowledge", "k1", "approve")
    from fastapi.testclient import TestClient
    other = login(TestClient(app), b)
    item_review(other, "img-001", "knowledge", "k1", "reject", "غير صحيح")
    with SessionLocal() as db:
        assert item_statuses(db)[("img-001", "knowledge", "k1")].status == "rejected"


def test_filters_by_images_location_and_source_type(client):
    _add_record()
    login(client, make_reviewer())
    assert "img-001" in client.get("/entries?images=yes").text
    assert "img-001" in client.get("/entries?images=syria").text
    assert "img-001" in client.get("/entries?images=todo").text
    assert "img-001" not in client.get("/entries?images=neighbouring").text
    assert "img-001" not in client.get("/entries?images=elsewhere").text
    assert "img-001" not in client.get("/entries?images=no").text
    assert "img-001" in client.get("/entries?source_type=local_farmer_knowledge").text
    assert "img-001" in client.get("/entries?source_type=needs_check").text
    assert "sample-001" not in client.get("/entries?source_type=local_farmer_knowledge").text
    assert "الصور" in client.get("/dashboard").text


def test_reimport_with_new_images_keeps_answer_reviews(client):
    plain = {k: v for k, v in RECORD.items() if k not in ("images", "knowledge_items", "reference_links")}
    _add_record(plain)
    login(client, make_reviewer())
    token = csrf_of(client, "/entries/img-001")
    client.post("/entries/img-001/review", data={"verdict": "approve", "csrf": token})
    r = _add_record()  # same question and answer, now with images
    assert r.updated == 1
    with SessionLocal() as db:
        e = db.get(Entry, "img-001")
        assert images_of(e) and e.reviews[0].content_hash == e.content_hash
    assert _add_record().unchanged == 1


def test_api_and_export_include_images(client):
    _add_record()
    key = make_agent_key()
    data = client.get("/api/entries/img-001", headers={"Authorization": f"Bearer {key}"}).json()
    assert data["images"][0]["license"] == "CC BY-NC 4.0" and data["source_types"]
    login(client, make_reviewer("مشرف", admin=True))
    item_review(client, "img-001", "image", IMG["image_id"], "approve")
    rows = [json.loads(line) for line in client.get("/admin/export.jsonl").text.splitlines()]
    row = next(r for r in rows if r["id"] == "img-001")
    assert row["images"][0]["review_status"] == "approved"
    assert "images" in client.get("/admin/export.csv").text.splitlines()[0]
