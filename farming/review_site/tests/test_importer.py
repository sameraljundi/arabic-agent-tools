import json

from sqlalchemy import select

from app.db import SessionLocal
from app.importer import import_lines, normalize
from app.models import Entry


def test_v2_fields_map_directly():
    rec = {"id": "x1", "topic": "قمح", "region": "حماة", "audience": "مزارع",
           "question_syrian_dialect": "سؤال", "answer_msa": "جواب",
           "source_urls": ["https://a.example/1"], "safety_critical": True,
           "time_sensitive": "false", "as_of": "2026-11", "confidence": "high"}
    n = normalize(rec)
    assert n["id"] == "x1" and n["question"] == "سؤال" and n["answer"] == "جواب"
    assert n["sources"] == ["https://a.example/1"]
    assert n["safety_critical"] is True and n["time_sensitive"] is False


def test_v1_style_fields_are_mapped_leniently():
    rec = {"Question": "شو بعمل؟", "Answer": "اعمل كذا", "category": "زيتون",
           "source": "https://a.example/x; https://b.example/y", "safety": "نعم", "Confidence": 0.8}
    n = normalize(rec)
    assert n["question"] == "شو بعمل؟" and n["answer"] == "اعمل كذا"
    assert n["topic"] == "زيتون"
    assert n["sources"] == ["https://a.example/x", "https://b.example/y"]
    assert n["safety_critical"] is True
    assert n["confidence"] == "0.8"
    assert n["id"].startswith("q-")  # stable id derived from the question


def test_sources_as_objects():
    n = normalize({"q": "س", "a": "ج", "references": [{"url": "https://x.example"}, {"title": "كتاب"}]})
    assert n["sources"] == ["https://x.example", "كتاب"]


def test_import_reports_bad_lines_and_upserts(app):
    lines = [
        json.dumps({"id": "n1", "question": "س١", "answer": "ج١"}, ensure_ascii=False),
        "not json",
        json.dumps({"id": "n2", "question": "س٢"}, ensure_ascii=False),
        "",
        "\ufeff" + json.dumps({"id": "n3", "q": "س٣", "a": "ج٣"}, ensure_ascii=False),
    ]
    with SessionLocal() as db:
        r = import_lines(db, lines)
        assert (r.created, r.skipped, len(r.errors)) == (2, 1, 2)
        again = import_lines(db, lines[:1])
        assert again.unchanged == 1
        changed = import_lines(db, [json.dumps({"id": "n1", "question": "س١", "answer": "ج١ معدل"}, ensure_ascii=False)])
        assert changed.updated == 1
        assert db.get(Entry, "n1").answer == "ج١ معدل"


def test_sample_file_loaded(app):
    with SessionLocal() as db:
        ids = db.scalars(select(Entry.id)).all()
    assert len(ids) == 4


def test_unmapped_fields_kept_for_display():
    from app.importer import extra_fields
    raw = json.dumps({"id": "a", "question": "س", "answer": "ج", "source_note": "حلقة إذاعية", "empty": ""}, ensure_ascii=False)
    assert extra_fields(raw) == {"source_note": "حلقة إذاعية"}
