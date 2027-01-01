from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


def now():
    return datetime.now(timezone.utc)


class Entry(Base):
    """One question/answer pair from the collection."""

    __tablename__ = "entries"

    id: Mapped[str] = mapped_column(String(120), primary_key=True)
    topic: Mapped[str] = mapped_column(String(200), default="", index=True)
    region: Mapped[str] = mapped_column(String(200), default="")
    audience: Mapped[str] = mapped_column(String(200), default="")
    question: Mapped[str] = mapped_column(Text, default="")
    answer: Mapped[str] = mapped_column(Text, default="")
    sources_json: Mapped[str] = mapped_column(Text, default="[]")
    safety_critical: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    time_sensitive: Mapped[bool] = mapped_column(Boolean, default=False)
    as_of: Mapped[str] = mapped_column(String(40), default="")
    confidence: Mapped[str] = mapped_column(String(40), default="")
    content_hash: Mapped[str] = mapped_column(String(64), default="")
    raw_json: Mapped[str] = mapped_column(Text, default="{}")
    source_file: Mapped[str] = mapped_column(String(300), default="")
    imported_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    reviews: Mapped[list["Review"]] = relationship(back_populates="entry", cascade="all, delete-orphan")
    notes: Mapped[list["AgentNote"]] = relationship(back_populates="entry", cascade="all, delete-orphan")


class Reviewer(Base):
    """An invited human expert. They sign in with a personal access code; only its hash is stored."""

    __tablename__ = "reviewers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    specialty: Mapped[str] = mapped_column(String(200), default="")
    contact: Mapped[str] = mapped_column(String(200), default="")
    code_hash: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    reviews: Mapped[list["Review"]] = relationship(back_populates="reviewer")


class Review(Base):
    """A human verdict. Every submission is kept; the newest per reviewer counts."""

    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entry_id: Mapped[str] = mapped_column(ForeignKey("entries.id", ondelete="CASCADE"), index=True)
    reviewer_id: Mapped[int] = mapped_column(ForeignKey("reviewers.id"), index=True)
    verdict: Mapped[str] = mapped_column(String(20))  # approve | needs_edit | reject
    edited_answer: Mapped[str] = mapped_column(Text, default="")
    comment: Mapped[str] = mapped_column(Text, default="")
    specialty: Mapped[str] = mapped_column(String(200), default="")
    content_hash: Mapped[str] = mapped_column(String(64), default="")  # entry version reviewed
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    entry: Mapped[Entry] = relationship(back_populates="reviews")
    reviewer: Mapped[Reviewer] = relationship(back_populates="reviews")


class AgentKey(Base):
    """API key for a research agent. Only the hash is stored."""

    __tablename__ = "agent_keys"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    key_hash: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class AgentNote(Base):
    """Research note from an agent. Shown to reviewers, never counted as a verdict."""

    __tablename__ = "agent_notes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entry_id: Mapped[str] = mapped_column(ForeignKey("entries.id", ondelete="CASCADE"), index=True)
    agent_key_id: Mapped[int] = mapped_column(ForeignKey("agent_keys.id"))
    agent_name: Mapped[str] = mapped_column(String(200))
    note: Mapped[str] = mapped_column(Text)
    sources_json: Mapped[str] = mapped_column(Text, default="[]")
    suggested_answer: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    entry: Mapped[Entry] = relationship(back_populates="notes")


class ItemReview(Base):
    """A reviewer's verdict on one reviewable item attached to an entry, judged on its own,
    separately from the answer: an image, or a knowledge item such as local farmer know-how.
    Items live in the entry's source record (raw_json); they are addressed by (item_type, item_id).
    Every submission is kept; the newest per reviewer and item counts."""

    __tablename__ = "item_reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entry_id: Mapped[str] = mapped_column(ForeignKey("entries.id", ondelete="CASCADE"), index=True)
    item_type: Mapped[str] = mapped_column(String(30))  # image | knowledge
    item_id: Mapped[str] = mapped_column(String(200))
    reviewer_id: Mapped[int] = mapped_column(ForeignKey("reviewers.id"), index=True)
    verdict: Mapped[str] = mapped_column(String(20))  # approve | reject | flag
    comment: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    reviewer: Mapped[Reviewer] = relationship()


class CropCard(Base):
    """A crop or tree planting card (farming/crop_cards/*.jsonl). The full card is kept as JSON;
    its facts and images are reviewed one by one through CardItemReview."""

    __tablename__ = "crop_cards"

    id: Mapped[str] = mapped_column(String(120), primary_key=True)
    crop_ar: Mapped[str] = mapped_column(String(200), default="")
    crop_en: Mapped[str] = mapped_column(String(200), default="")
    category: Mapped[str] = mapped_column(String(100), default="")
    raw_json: Mapped[str] = mapped_column(Text, default="{}")
    source_file: Mapped[str] = mapped_column(String(300), default="")
    imported_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class CardItemReview(Base):
    """A reviewer's verdict on one fact or image of a crop card. Newest per reviewer counts.
    A fact's id is its section plus a hash of its text, so an edited fact needs a fresh review."""

    __tablename__ = "card_item_reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    card_id: Mapped[str] = mapped_column(ForeignKey("crop_cards.id", ondelete="CASCADE"), index=True)
    item_type: Mapped[str] = mapped_column(String(30))  # fact | image
    item_id: Mapped[str] = mapped_column(String(200))
    reviewer_id: Mapped[int] = mapped_column(ForeignKey("reviewers.id"), index=True)
    verdict: Mapped[str] = mapped_column(String(20))  # approve | reject | flag
    comment: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    reviewer: Mapped[Reviewer] = relationship()
