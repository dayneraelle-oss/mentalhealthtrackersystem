from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.mood import Mood, MoodHistory
from app.schemas.mood import MoodCreate, MoodResponse, MoodUpdate, MoodAnalytics
from app.services.analytics import get_mood_analytics, get_mood_trends

router = APIRouter()


@router.post("/", response_model=MoodResponse, status_code=201)
def create_mood(
    mood: MoodCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new mood entry.
    
    Args:
        mood: MoodCreate schema with mood data
        db: Database session
    
    Returns:
        Created mood entry
    """
    try:
        db_mood = Mood(
            user_id=mood.user_id,
            mood_level=mood.mood_level,
            emotion=mood.emotion,
            stress_level=mood.stress_level,
            notes=mood.notes,
            location=mood.location,
            activities=mood.activities,
            sleep_quality=mood.sleep_quality,
            exercise_done=mood.exercise_done,
            created_at=datetime.utcnow()
        )
        db.add(db_mood)
        db.commit()
        db.refresh(db_mood)
        return db_mood
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to create mood: {str(e)}")


@router.get("/{mood_id}", response_model=MoodResponse)
def get_mood(
    mood_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific mood entry by ID.
    
    Args:
        mood_id: ID of the mood entry
        db: Database session
    
    Returns:
        Mood entry details
    """
    mood = db.query(Mood).filter(Mood.id == mood_id).first()
    if not mood:
        raise HTTPException(status_code=404, detail="Mood not found")
    return mood


@router.get("/user/{user_id}", response_model=List[MoodResponse])
def get_user_moods(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    days: int = Query(7, ge=1),
    db: Session = Depends(get_db)
):
    """
    Get all mood entries for a specific user.
    
    Args:
        user_id: ID of the user
        skip: Number of records to skip (pagination)
        limit: Number of records to return
        days: Get moods from the last N days
        db: Database session
    
    Returns:
        List of mood entries
    """
    date_from = datetime.utcnow() - timedelta(days=days)
    
    moods = db.query(Mood).filter(
        Mood.user_id == user_id,
        Mood.created_at >= date_from
    ).order_by(Mood.created_at.desc()).offset(skip).limit(limit).all()
    
    return moods


@router.put("/{mood_id}", response_model=MoodResponse)
def update_mood(
    mood_id: int,
    mood_update: MoodUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a mood entry.
    
    Args:
        mood_id: ID of the mood entry
        mood_update: Updated mood data
        db: Database session
    
    Returns:
        Updated mood entry
    """
    db_mood = db.query(Mood).filter(Mood.id == mood_id).first()
    if not db_mood:
        raise HTTPException(status_code=404, detail="Mood not found")
    
    try:
        updates = mood_update.model_dump(exclude_unset=True)
        for field_name, value in updates.items():
            setattr(db_mood, field_name, value)
        
        db_mood.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_mood)
        return db_mood
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to update mood: {str(e)}")


@router.delete("/{mood_id}")
def delete_mood(
    mood_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a mood entry.
    
    Args:
        mood_id: ID of the mood entry
        db: Database session
    
    Returns:
        Confirmation message
    """
    db_mood = db.query(Mood).filter(Mood.id == mood_id).first()
    if not db_mood:
        raise HTTPException(status_code=404, detail="Mood not found")
    
    try:
        db.delete(db_mood)
        db.commit()
        return {"message": "Mood entry deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to delete mood: {str(e)}")


@router.get("/user/{user_id}/analytics", response_model=MoodAnalytics)
def get_mood_analysis(
    user_id: int,
    days: int = Query(7, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """
    Get mood analytics and trends for a user.
    
    Args:
        user_id: ID of the user
        days: Analysis period in days
        db: Database session
    
    Returns:
        Mood analytics and statistics
    """
    try:
        analytics = get_mood_analytics(user_id, days, db)
        return analytics
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to get analytics: {str(e)}")


@router.get("/user/{user_id}/trends")
def get_mood_trends_data(
    user_id: int,
    time_range: str = Query("week", pattern=r"^(day|week|month|year)$"),
    db: Session = Depends(get_db)
):
    """
    Get mood trends over time.
    
    Args:
        user_id: ID of the user
        time_range: Time range for trends (day, week, month, year)
        db: Database session
    
    Returns:
        Mood trend data
    """
    try:
        trends = get_mood_trends(user_id, time_range, db)
        return trends
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to get trends: {str(e)}")


@router.get("/user/{user_id}/daily-summary")
def get_daily_mood_summary(
    user_id: int,
    date: str = None,
    db: Session = Depends(get_db)
):
    """
    Get mood summary for a specific day.
    
    Args:
        user_id: ID of the user
        date: Date in YYYY-MM-DD format (defaults to today)
        db: Database session
    
    Returns:
        Daily mood summary
    """
    try:
        if date:
            target_date = datetime.strptime(date, "%Y-%m-%d")
        else:
            target_date = datetime.utcnow()
        
        start_of_day = target_date.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + timedelta(days=1)
        
        moods = db.query(Mood).filter(
            Mood.user_id == user_id,
            Mood.created_at >= start_of_day,
            Mood.created_at < end_of_day
        ).all()
        
        if not moods:
            return {
                "date": target_date.date(),
                "mood_count": 0,
                "average_stress": 0,
                "moods": []
            }
        
        avg_stress = sum([m.stress_level for m in moods]) / len(moods)
        
        return {
            "date": target_date.date(),
            "mood_count": len(moods),
            "average_stress": round(avg_stress, 2),
            "moods": moods
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to get daily summary: {str(e)}")
