"""Open feedback: one-tap confirmations, corrections, comments and suggested datasets from anyone,
held in a queue until a signed-in reviewer accepts them.

Publishing rule: a piece of feedback is shown on the open pages only when its status is "accepted",
it was sent on the text that is still current, and, for a safety-critical Q&A answer, a second
reviewer (not the one who accepted it) has also agreed with it.
"""
import re
import threading
import time
from collections import deque

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Entry, Feedback

TARGET_TYPES = ("entry", "card", "catalogue", "page", "new")
KINDS = ("confirm", "correction", "comment", "suggestion")
STATUSES = ("pending", "accepted", "rejected")

KIND_LABELS_AR = {"confirm": "تأكيد", "correction": "تصحيح", "comment": "تعليق", "suggestion": "اقتراح جديد"}
STATUS_LABELS_AR = {"pending": "بانتظار مراجع", "accepted": "مقبول", "rejected": "مرفوض"}
TARGET_LABELS_AR = {"entry": "سؤال وجواب", "card": "بطاقة محصول", "catalogue": "مصدر بيانات أو جهة",
                    "page": "دليل أو صفحة", "new": "مصدر جديد مقترح"}

# Quick "what's wrong" choices. Key -> Arabic label.
REASONS_QA = {
    "wrong": "معلومة خاطئة", "amount": "كمية أو جرعة أو موعد خاطئ", "missing": "ينقصه شيء مهم",
    "outdated": "قديم", "danger": "قد يسبب ضرراً", "photo": "الصورة لا تطابق", "unclear": "غير واضح", "other": "شيء آخر",
}
REASONS_DATA = {
    "link": "الرابط لا يعمل أو خاطئ", "license": "الترخيص خاطئ", "description": "الوصف خاطئ أو ناقص",
    "publisher": "الجهة الناشرة خاطئة", "moved": "نُقل أو توقف", "other": "شيء آخر",
}
ROLES_AR = {
    "farmer": "مزارع", "agronomist": "مهندس زراعي", "vet": "طبيب بيطري", "researcher": "باحث",
    "student": "طالب", "other": "غير ذلك",
}
VOTES = ("agree", "disagree")

MAX_FIELD = 4000
MAX_LINKS = 3

_AR_DIACRITICS = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")


def normalize(text: str) -> str:
    """Loose Arabic matching for search: no diacritics or tatweel, one form of alef, yaa and taa marbuta."""
    t = _AR_DIACRITICS.sub("", (text or "").lower())
    return (t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")
             .replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي"))


def matches(query: str, *texts: str) -> bool:
    words = [w for w in normalize(query).split() if w]
    if not words:
        return True
    hay = normalize(" ".join(t or "" for t in texts))
    return all(w in hay for w in words)


def too_many_links(*texts: str) -> bool:
    return sum(len(re.findall(r"https?://|www\.", t or "", re.I)) for t in texts) > MAX_LINKS


def clean(value: str, limit: int = MAX_FIELD) -> str:
    return (value or "").replace("\x00", "").strip()[:limit]


# ----------------------------------------------------------------- rate limits
class RateLimiter:
    """Sliding-window limits kept in memory (the site runs as one process). Keys are the client's
    address; nothing is written to the database."""

    def __init__(self):
        self._hits: dict[tuple, deque] = {}
        self._lock = threading.Lock()

    def allow(self, bucket: str, key: str, limits: list[tuple[int, int]]) -> bool:
        """limits: [(max_hits, window_seconds), ...]. Records the hit only if every limit allows it."""
        now_ = time.monotonic()
        longest = max(w for _, w in limits)
        with self._lock:
            q = self._hits.setdefault((bucket, key), deque())
            while q and now_ - q[0] > longest:
                q.popleft()
            for max_hits, window in limits:
                if sum(1 for t in q if now_ - t <= window) >= max_hits:
                    return False
            q.append(now_)
            if len(self._hits) > 50_000:  # keep memory bounded
                self._hits = {k: v for k, v in self._hits.items() if v and now_ - v[-1] < 3600}
            return True

    def reset(self):
        with self._lock:
            self._hits.clear()


LIMITS = {
    # per visitor address
    "text": [(6, 600), (30, 86400)],  # corrections, comments, suggestions
    "confirm": [(40, 3600), (200, 86400)],
    # whole site, as a flood guard
    "all_text": [(300, 3600)],
    "all_confirm": [(2000, 3600)],
}
limiter = RateLimiter()


# -------------------------------------------------------------- publish rules
def agree_votes(fb: Feedback) -> set[int]:
    latest = {}
    for v in sorted(fb.votes, key=lambda v: (v.created_at, v.id)):
        latest[v.reviewer_id] = v.vote
    return {rid for rid, vote in latest.items() if vote == "agree"}


def disagree_votes(fb: Feedback) -> set[int]:
    latest = {}
    for v in sorted(fb.votes, key=lambda v: (v.created_at, v.id)):
        latest[v.reviewer_id] = v.vote
    return {rid for rid, vote in latest.items() if vote == "disagree"}


def needs_second(fb: Feedback, db: Session) -> bool:
    """Corrections to safety-critical answers need a second reviewer's agreement."""
    if fb.target_type != "entry" or fb.kind != "correction":
        return False
    entry = db.get(Entry, fb.target_id)
    return bool(entry and entry.safety_critical)


def is_published(fb: Feedback, db: Session, current_hash: str | None = None) -> bool:
    if fb.status != "accepted":
        return False
    if current_hash is not None and fb.content_hash and fb.content_hash != current_hash:
        return False
    if needs_second(fb, db):
        return bool(agree_votes(fb) - {fb.decided_by})
    return True


def published_for(db: Session, target_type: str, target_id: str, current_hash: str | None = None) -> list[Feedback]:
    rows = db.scalars(select(Feedback).where(Feedback.target_type == target_type, Feedback.target_id == target_id,
                                             Feedback.status == "accepted")
                      .order_by(Feedback.decided_at, Feedback.id)).all()
    return [f for f in rows if is_published(f, db, current_hash)]


def pending_count(db: Session) -> int:
    return len(db.scalars(select(Feedback.id).where(Feedback.status == "pending")).all())
