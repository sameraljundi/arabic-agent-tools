"""How an entry's review status is worked out from human verdicts.

Only the newest verdict from each reviewer counts, and only if it was made on the
entry's current text (same content hash). Agent notes never count.

  rejected            any counted verdict is "reject"
  needs_edit          otherwise, any counted verdict is "needs_edit"
  approved            otherwise, approvals >= required (2 if safety_critical, else 1)
  needs_second        otherwise, at least one approval but fewer than required
  unreviewed          no counted verdicts
"""
from collections import Counter
from dataclasses import dataclass, field

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Entry, Review

VERDICTS = ("approve", "needs_edit", "reject")
STATUSES = ("unreviewed", "needs_second", "approved", "needs_edit", "rejected")

STATUS_LABELS_AR = {
    "unreviewed": "بانتظار المراجعة",
    "needs_second": "تحتاج موافقة ثانية",
    "approved": "معتمدة",
    "needs_edit": "تحتاج تعديل",
    "rejected": "مرفوضة",
}
VERDICT_LABELS_AR = {"approve": "موافقة", "needs_edit": "تحتاج تعديل", "reject": "رفض"}


def required_approvals(entry: Entry) -> int:
    return 2 if entry.safety_critical else 1


@dataclass
class EntryStatus:
    status: str
    approvals: int
    required: int
    counted: list = field(default_factory=list)  # newest Review per reviewer, current version
    stale: list = field(default_factory=list)  # newest Review per reviewer, older version


def latest_per_reviewer(reviews):
    latest = {}
    for r in sorted(reviews, key=lambda r: (r.created_at, r.id)):
        latest[r.reviewer_id] = r
    return list(latest.values())


def compute(entry: Entry, reviews=None) -> EntryStatus:
    reviews = entry.reviews if reviews is None else reviews
    latest = latest_per_reviewer(reviews)
    counted = [r for r in latest if r.content_hash == entry.content_hash]
    stale = [r for r in latest if r.content_hash != entry.content_hash]
    verdicts = Counter(r.verdict for r in counted)
    required = required_approvals(entry)
    approvals = verdicts["approve"]
    if verdicts["reject"]:
        status = "rejected"
    elif verdicts["needs_edit"]:
        status = "needs_edit"
    elif approvals >= required:
        status = "approved"
    elif approvals:
        status = "needs_second"
    else:
        status = "unreviewed"
    return EntryStatus(status, approvals, required, counted, stale)


def all_statuses(db: Session) -> dict[str, EntryStatus]:
    """Status for every entry, in two queries (fine for tens of thousands of rows)."""
    entries = db.scalars(select(Entry)).all()
    by_entry: dict[str, list] = {}
    for r in db.scalars(select(Review)).all():
        by_entry.setdefault(r.entry_id, []).append(r)
    return {e.id: compute(e, by_entry.get(e.id, [])) for e in entries}
