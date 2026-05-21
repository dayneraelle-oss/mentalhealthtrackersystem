from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.reminder import Reminder, ReminderLog
from app.schemas.reminder import (
    ReminderCreate,
    ReminderResponse,
    ReminderUpdate,
    ReminderLogResponse
)
from app.services.reminder_Service import schedule_reminder

router = APIRouter()


@router.post("/", response_model=ReminderResponse, status_code=201)
def create_reminder(
    reminder: ReminderCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new reminder.
    
    Args:
        reminder: ReminderCreate schema with reminder data
        db: Database session
    
    Returns:
        Created reminder
    """
    try:
        db_reminder = Reminder(
            user_id=reminder.user_id,
            title=reminder.title,
            description=reminder.description,
            reminder_type=reminder.reminder_type,
            scheduled_time=reminder.scheduled_time,
            frequency=reminder.frequency,
            is_active=reminder.is_active if reminder.is_active is not None else True,
            notification_method=reminder.notification_method,
            priority=reminder.priority,
            created_at=datetime.utcnow()
        )
        
        # Calculate next send time
        db_reminder.next_send = schedule_reminder(
            reminder.scheduled_time,
            reminder.frequency
        )
        
        db.add(db_reminder)
        db.commit()
        db.refresh(db_reminder)
        return db_reminder
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to create reminder: {str(e)}")


@router.get("/{reminder_id}", response_model=ReminderResponse)
def get_reminder(
    reminder_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific reminder by ID.
    
    Args:
        reminder_id: ID of the reminder
        db: Database session
    
    Returns:
        Reminder details
    """
    reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder


@router.get("/user/{user_id}", response_model=List[ReminderResponse])
def get_user_reminders(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    active_only: bool = Query(True),
    db: Session = Depends(get_db)
):
    """
    Get all reminders for a specific user.
    
    Args:
        user_id: ID of the user
        skip: Number of records to skip (pagination)
        limit: Number of records to return
        active_only: Filter only active reminders
        db: Database session
    
    Returns:
        List of reminders
    """
    query = db.query(Reminder).filter(Reminder.user_id == user_id)
    
    if active_only:
        query = query.filter(Reminder.is_active == True)
    
    reminders = query.offset(skip).limit(limit).all()
    return reminders


@router.put("/{reminder_id}", response_model=ReminderResponse)
def update_reminder(
    reminder_id: int,
    reminder_update: ReminderUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a reminder.
    
    Args:
        reminder_id: ID of the reminder
        reminder_update: Updated reminder data
        db: Database session
    
    Returns:
        Updated reminder
    """
    db_reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not db_reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    
    try:
        updates = reminder_update.model_dump(exclude_unset=True)
        if "scheduled_time" in updates:
            db_reminder.scheduled_time = updates["scheduled_time"]
            db_reminder.next_send = schedule_reminder(
                updates["scheduled_time"],
                db_reminder.frequency
            )
        if "frequency" in updates:
            db_reminder.frequency = updates["frequency"]
            db_reminder.next_send = schedule_reminder(
                db_reminder.scheduled_time,
                updates["frequency"]
            )
        for field_name, value in updates.items():
            if field_name not in {"scheduled_time", "frequency"}:
                setattr(db_reminder, field_name, value)
        
        db_reminder.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_reminder)
        return db_reminder
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to update reminder: {str(e)}")


@router.delete("/{reminder_id}")
def delete_reminder(
    reminder_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a reminder.
    
    Args:
        reminder_id: ID of the reminder
        db: Database session
    
    Returns:
        Confirmation message
    """
    db_reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not db_reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    
    try:
        db.delete(db_reminder)
        db.commit()
        return {"message": "Reminder deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to delete reminder: {str(e)}")


@router.get("/{reminder_id}/logs", response_model=List[ReminderLogResponse])
def get_reminder_logs(
    reminder_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    Get logs for a specific reminder.
    
    Args:
        reminder_id: ID of the reminder
        skip: Number of records to skip
        limit: Number of records to return
        db: Database session
    
    Returns:
        List of reminder logs
    """
    logs = db.query(ReminderLog).filter(
        ReminderLog.reminder_id == reminder_id
    ).order_by(ReminderLog.sent_at.desc()).offset(skip).limit(limit).all()
    return logs


@router.post("/{reminder_id}/test")
def test_reminder(
    reminder_id: int,
    db: Session = Depends(get_db)
):
    """
    Send a test reminder.
    
    Args:
        reminder_id: ID of the reminder
        db: Database session
    
    Returns:
        Test result
    """
    reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    
    try:
        # Log the test reminder
        log = ReminderLog(
            reminder_id=reminder_id,
            user_id=reminder.user_id,
            status="sent",
            sent_at=datetime.utcnow()
        )
        db.add(log)
        db.commit()
        
        return {
            "message": "Test reminder sent successfully",
            "reminder_id": reminder_id,
            "sent_at": datetime.utcnow()
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to send test reminder: {str(e)}")


@router.get("/user/{user_id}/upcoming")
def get_upcoming_reminders(
    user_id: int,
    hours: int = Query(24, ge=1, le=720),
    db: Session = Depends(get_db)
):
    """
    Get reminders scheduled for the next N hours.
    
    Args:
        user_id: ID of the user
        hours: Look ahead period in hours
        db: Database session
    
    Returns:
        List of upcoming reminders
    """
    now = datetime.utcnow()
    future = now + timedelta(hours=hours)
    
    upcoming = db.query(Reminder).filter(
        Reminder.user_id == user_id,
        Reminder.is_active == True,
        Reminder.next_send >= now,
        Reminder.next_send <= future
    ).order_by(Reminder.next_send).all()
    
    return {
        "user_id": user_id,
        "lookup_period_hours": hours,
        "count": len(upcoming),
        "reminders": upcoming
    }
