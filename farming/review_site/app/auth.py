"""Invite-code sign-in. Each reviewer gets a personal, high-entropy access code (shown once);
the database keeps only its SHA-256 hash. Sessions are signed cookies."""
import hashlib
import hmac
import secrets

from fastapi import Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from .db import get_db
from .models import AgentKey, Reviewer


def new_code() -> str:
    # ~190 bits; URL-safe so it can travel inside a WhatsApp/SMS link.
    return secrets.token_urlsafe(24)


def hash_secret(value: str) -> str:
    return hashlib.sha256(value.strip().encode("utf-8")).hexdigest()


def find_reviewer_by_code(db: Session, code: str) -> Reviewer | None:
    if not code:
        return None
    reviewer = db.scalar(select(Reviewer).where(Reviewer.code_hash == hash_secret(code)))
    if reviewer and reviewer.active:
        return reviewer
    return None


def csrf_token(request: Request) -> str:
    token = request.session.get("csrf")
    if not token:
        token = secrets.token_urlsafe(24)
        request.session["csrf"] = token
    return token


def check_csrf(request: Request, submitted: str | None):
    expected = request.session.get("csrf")
    if not expected or not submitted or not hmac.compare_digest(expected, submitted):
        raise HTTPException(status_code=403, detail="انتهت صلاحية الصفحة، أعد تحميلها وحاول مجدداً")


class LoginRequired(Exception):
    pass


def current_reviewer(request: Request, db: Session = Depends(get_db)) -> Reviewer:
    rid = request.session.get("reviewer_id")
    reviewer = db.get(Reviewer, rid) if rid else None
    if reviewer is None or not reviewer.active:
        request.session.pop("reviewer_id", None)
        raise LoginRequired()
    return reviewer


def current_admin(reviewer: Reviewer = Depends(current_reviewer)) -> Reviewer:
    if not reviewer.is_admin:
        raise HTTPException(status_code=403, detail="هذه الصفحة للمشرف فقط")
    return reviewer


def current_agent(request: Request, db: Session = Depends(get_db)) -> AgentKey:
    header = request.headers.get("authorization", "")
    token = header[7:].strip() if header.lower().startswith("bearer ") else ""
    if not token:
        raise HTTPException(status_code=401, detail="Missing bearer token")
    key = db.scalar(select(AgentKey).where(AgentKey.key_hash == hash_secret(token)))
    if key is None or not key.active:
        raise HTTPException(status_code=401, detail="Invalid or revoked agent key")
    return key
