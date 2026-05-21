from collections import Counter
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.journal import Journal, JournalPrompt
from app.schemas.journal import (
    JournalCreate,
    JournalPromptCreate,
    JournalPromptResponse,
    JournalResponse,
    JournalUpdate,
)


router = APIRouter()


def _split_tags(tags: str | None) -> list[str] | None:
    if not tags:
        return None
    return [tag.strip() for tag in tags.split(",") if tag.strip()]


def _join_tags(tags: list[str] | None) -> str | None:
    if not tags:
        return None
    return ",".join(tag.strip() for tag in tags if tag.strip())


def _serialize_entry(entry: Journal) -> dict:
    return {
        "id": entry.id,
        "user_id": entry.user_id,
        "title": entry.title,
        "content": entry.content,
        "mood": entry.mood,
        "tags": _split_tags(entry.tags),
        "category": entry.category,
        "is_private": entry.is_private,
        "created_at": entry.created_at,
        "updated_at": entry.updated_at,
    }


@router.get("/prompts/", response_model=list[JournalPromptResponse])
def get_journal_prompts(db: Session = Depends(get_db)):
    prompts = db.query(JournalPrompt).filter(JournalPrompt.is_active.is_(True)).all()
    return prompts


@router.post(
    "/prompts/",
    response_model=JournalPromptResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_journal_prompt(
    prompt_data: JournalPromptCreate,
    db: Session = Depends(get_db),
):
    prompt = JournalPrompt(
        prompt=prompt_data.prompt,
        category=prompt_data.category,
        is_active=prompt_data.is_active,
    )
    db.add(prompt)
    db.commit()
    db.refresh(prompt)
    return prompt


@router.post("/", response_model=JournalResponse, status_code=status.HTTP_201_CREATED)
def create_journal_entry(entry: JournalCreate, db: Session = Depends(get_db)):
    db_entry = Journal(
        user_id=entry.user_id,
        title=entry.title,
        content=entry.content,
        mood=entry.mood,
        tags=_join_tags(entry.tags),
        category=entry.category,
        is_private=entry.is_private,
        created_at=datetime.utcnow(),
    )
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return _serialize_entry(db_entry)


@router.get("/user/{user_id}", response_model=list[JournalResponse])
def get_user_journals(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    category: str | None = Query(None),
    search: str | None = Query(None),
    days: int = Query(30, ge=1),
    db: Session = Depends(get_db),
):
    date_from = datetime.utcnow() - timedelta(days=days)
    query = db.query(Journal).filter(
        Journal.user_id == user_id,
        Journal.is_archived.is_(False),
        Journal.created_at >= date_from,
    )
    if category:
        query = query.filter(Journal.category == category)
    if search:
        query = query.filter(
            (Journal.title.ilike(f"%{search}%")) | (Journal.content.ilike(f"%{search}%"))
        )
    entries = query.order_by(Journal.created_at.desc()).offset(skip).limit(limit).all()
    return [_serialize_entry(entry) for entry in entries]


@router.get("/user/{user_id}/statistics")
def get_journal_statistics(
    user_id: int,
    days: int = Query(30, ge=1),
    db: Session = Depends(get_db),
):
    date_from = datetime.utcnow() - timedelta(days=days)
    entries = db.query(Journal).filter(
        Journal.user_id == user_id,
        Journal.is_archived.is_(False),
        Journal.created_at >= date_from,
    ).all()
    categories = Counter(entry.category or "Uncategorized" for entry in entries)
    moods = Counter(entry.mood for entry in entries if entry.mood)
    return {
        "total_entries": len(entries),
        "entries_this_period": len(entries),
        "average_entries_per_day": round(len(entries) / days, 2),
        "categories": dict(categories),
        "most_used_mood": moods.most_common(1)[0][0] if moods else None,
        "period_days": days,
    }


@router.get("/{entry_id}", response_model=JournalResponse)
def get_journal_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(Journal).filter(Journal.id == entry_id).first()
    if entry is None or entry.is_archived:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    return _serialize_entry(entry)


@router.put("/{entry_id}", response_model=JournalResponse)
def update_journal_entry(
    entry_id: int,
    entry_update: JournalUpdate,
    db: Session = Depends(get_db),
):
    entry = db.query(Journal).filter(Journal.id == entry_id).first()
    if entry is None or entry.is_archived:
        raise HTTPException(status_code=404, detail="Journal entry not found")

    updates = entry_update.model_dump(exclude_unset=True)
    if "tags" in updates:
        updates["tags"] = _join_tags(updates["tags"])
    for field_name, value in updates.items():
        setattr(entry, field_name, value)
    entry.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(entry)
    return _serialize_entry(entry)


@router.delete("/{entry_id}")
def delete_journal_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(Journal).filter(Journal.id == entry_id).first()
    if entry is None or entry.is_archived:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    entry.is_archived = True
    entry.updated_at = datetime.utcnow()
    db.commit()
    return {"message": "Journal entry archived successfully"}
