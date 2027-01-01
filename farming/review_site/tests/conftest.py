import os
import re

os.environ["APP_NO_AUTOCREATE"] = "1"

import pytest
from fastapi.testclient import TestClient

from app.auth import hash_secret
from app.db import SessionLocal
from app.importer import import_lines
from app.main import create_app
from app.models import AgentKey, Reviewer

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample_entries.jsonl")


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.delenv("BOOTSTRAP_ADMIN_CODE", raising=False)
    url = os.environ.get("TEST_DATABASE_URL")  # e.g. a throwaway local Postgres
    if url:
        from app.db import Base, init_engine
        Base.metadata.drop_all(init_engine(url))
    application = create_app(url or f"sqlite:///{tmp_path}/test.db")
    with SessionLocal() as db, open(SAMPLE, encoding="utf-8") as fh:
        import_lines(db, fh, "sample_entries.jsonl")
    return application


def make_reviewer(name="مراجع", admin=False, specialty="مهندس زراعي"):
    code = f"code-{name}-{'admin' if admin else 'rev'}-0123456789"
    with SessionLocal() as db:
        db.add(Reviewer(name=name, specialty=specialty, code_hash=hash_secret(code), is_admin=admin))
        db.commit()
    return code


def make_agent_key(name="agent-1"):
    key = f"agk_test_{name}_0123456789"
    with SessionLocal() as db:
        db.add(AgentKey(name=name, key_hash=hash_secret(key)))
        db.commit()
    return key


def csrf_of(client, path="/login"):
    html = client.get(path).text
    m = re.search(r'name="csrf" value="([^"]+)"', html)
    assert m, f"no csrf token on {path}"
    return m.group(1)


def login(client, code):
    token = csrf_of(client)
    r = client.post("/login", data={"code": code, "csrf": token}, follow_redirects=False)
    assert r.status_code == 303, r.text
    return client


@pytest.fixture
def client(app):
    return TestClient(app)
