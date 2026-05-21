import json

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.trigger import Trigger, TriggerLog, TriggerPattern
from app.schemas.trigger import (
    TriggerCreate,
    TriggerResponse,
    TriggerUpdate,
    TriggerLogCreate,
    TriggerLogResponse,
    TriggerPatternResponse
)
from app.services.analytics import analyze_trigger_patterns

router = APIRouter()


@router.post("/", response_model=TriggerResponse, status_code=201)
def create_trigger(
    trigger: TriggerCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new trigger identification.
    
    Args:
        trigger: TriggerCreate schema with trigger data
        db: Database session
    
    Returns:
        Created trigger
    """
    try:
        db_trigger = Trigger(
            user_id=trigger.user_id,
            name=trigger.name,
            description=trigger.description,
            trigger_type=trigger.trigger_type,
            severity=trigger.severity,
            impact_level=trigger.impact_level,
            frequency=trigger.frequency,
            response=trigger.response,
            coping_strategies=trigger.coping_strategies,
            effectiveness_score=trigger.effectiveness_score,
            time_of_day=trigger.time_of_day,
            season=trigger.season,
            day_of_week=trigger.day_of_week,
            created_at=datetime.utcnow()
        )
        db.add(db_trigger)
        db.commit()
        db.refresh(db_trigger)
        return db_trigger
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to create trigger: {str(e)}")


@router.get("/{trigger_id}", response_model=TriggerResponse)
def get_trigger(
    trigger_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific trigger by ID.
    
    Args:
        trigger_id: ID of the trigger
        db: Database session
    
    Returns:
        Trigger details
    """
    trigger = db.query(Trigger).filter(Trigger.id == trigger_id).first()
    if not trigger:
        raise HTTPException(status_code=404, detail="Trigger not found")
    return trigger


@router.get("/user/{user_id}", response_model=List[TriggerResponse])
def get_user_triggers(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    trigger_type: str = Query(None),
    severity: str = Query(None),
    active_only: bool = Query(True),
    db: Session = Depends(get_db)
):
    """
    Get all triggers for a specific user.
    
    Args:
        user_id: ID of the user
        skip: Number of records to skip
        limit: Number of records to return
        trigger_type: Filter by trigger type
        severity: Filter by severity
        active_only: Filter only active triggers
        db: Database session
    
    Returns:
        List of triggers
    """
    query = db.query(Trigger).filter(Trigger.user_id == user_id)
    
    if active_only:
        query = query.filter(Trigger.is_active == "active")
    
    if trigger_type:
        query = query.filter(Trigger.trigger_type == trigger_type)
    
    if severity:
        query = query.filter(Trigger.severity == severity)
    
    triggers = query.order_by(Trigger.created_at.desc()).offset(skip).limit(limit).all()
    return triggers


@router.put("/{trigger_id}", response_model=TriggerResponse)
def update_trigger(
    trigger_id: int,
    trigger_update: TriggerUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a trigger.
    
    Args:
        trigger_id: ID of the trigger
        trigger_update: Updated trigger data
        db: Database session
    
    Returns:
        Updated trigger
    """
    db_trigger = db.query(Trigger).filter(Trigger.id == trigger_id).first()
    if not db_trigger:
        raise HTTPException(status_code=404, detail="Trigger not found")
    
    try:
        updates = trigger_update.model_dump(exclude_unset=True)
        for field_name, value in updates.items():
            setattr(db_trigger, field_name, value)
        
        db_trigger.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_trigger)
        return db_trigger
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to update trigger: {str(e)}")


@router.delete("/{trigger_id}")
def delete_trigger(
    trigger_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a trigger.
    
    Args:
        trigger_id: ID of the trigger
        db: Database session
    
    Returns:
        Confirmation message
    """
    db_trigger = db.query(Trigger).filter(Trigger.id == trigger_id).first()
    if not db_trigger:
        raise HTTPException(status_code=404, detail="Trigger not found")
    
    try:
        db.delete(db_trigger)
        db.commit()
        return {"message": "Trigger deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to delete trigger: {str(e)}")


@router.post("/{trigger_id}/log", response_model=TriggerLogResponse)
def log_trigger_incident(
    trigger_id: int,
    log: TriggerLogCreate,
    db: Session = Depends(get_db)
):
    """
    Log a trigger incident.
    
    Args:
        trigger_id: ID of the trigger
        log: TriggerLogCreate schema with incident data
        db: Database session
    
    Returns:
        Created trigger log
    """
    trigger = db.query(Trigger).filter(Trigger.id == trigger_id).first()
    if not trigger:
        raise HTTPException(status_code=404, detail="Trigger not found")
    
    try:
        db_log = TriggerLog(
            trigger_id=trigger_id,
            user_id=trigger.user_id,
            description=log.description,
            mood_before=log.mood_before,
            mood_after=log.mood_after,
            stress_level_before=log.stress_level_before,
            stress_level_after=log.stress_level_after,
            coping_strategy_used=log.coping_strategy_used,
            was_effective=log.was_effective,
            location=log.location,
            people_involved=log.people_involved,
            environmental_factors=log.environmental_factors,
            occurred_at=log.occurred_at if log.occurred_at else datetime.utcnow()
        )
        
        # Update trigger's last_triggered
        trigger.last_triggered = datetime.utcnow()
        
        db.add(db_log)
        db.commit()
        db.refresh(db_log)
        return db_log
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to log trigger incident: {str(e)}")


@router.get("/{trigger_id}/logs", response_model=List[TriggerLogResponse])
def get_trigger_logs(
    trigger_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    days: int = Query(30, ge=1),
    db: Session = Depends(get_db)
):
    """
    Get logs for a specific trigger.
    
    Args:
        trigger_id: ID of the trigger
        skip: Number of records to skip
        limit: Number of records to return
        days: Get logs from the last N days
        db: Database session
    
    Returns:
        List of trigger logs
    """
    date_from = datetime.utcnow() - timedelta(days=days)
    
    logs = db.query(TriggerLog).filter(
        TriggerLog.trigger_id == trigger_id,
        TriggerLog.occurred_at >= date_from
    ).order_by(TriggerLog.occurred_at.desc()).offset(skip).limit(limit).all()
    return logs


@router.get("/user/{user_id}/patterns", response_model=List[TriggerPatternResponse])
def get_trigger_patterns(
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get identified trigger patterns for a user.
    
    Args:
        user_id: ID of the user
        db: Database session
    
    Returns:
        List of trigger patterns
    """
    patterns = db.query(TriggerPattern).filter(
        TriggerPattern.user_id == user_id
    ).order_by(TriggerPattern.occurrence_count.desc()).all()
    serialized_patterns = []
    for pattern in patterns:
        serialized_patterns.append(
            {
                "id": pattern.id,
                "user_id": pattern.user_id,
                "pattern_name": pattern.pattern_name,
                "description": pattern.description,
                "triggers": json.loads(pattern.triggers) if pattern.triggers else [],
                "recommended_strategies": pattern.recommended_strategies,
                "occurrence_count": pattern.occurrence_count,
                "confidence_score": pattern.confidence_score,
                "common_factors": pattern.common_factors,
                "created_at": pattern.created_at,
                "updated_at": pattern.updated_at,
                "last_detected": pattern.last_detected,
            }
        )
    return serialized_patterns


@router.post("/user/{user_id}/analyze-patterns")
def analyze_patterns(
    user_id: int,
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """
    Analyze trigger patterns for a user.
    
    Args:
        user_id: ID of the user
        days: Analysis period in days
        db: Database session
    
    Returns:
        Pattern analysis results
    """
    try:
        patterns = analyze_trigger_patterns(user_id, days, db)
        return {
            "user_id": user_id,
            "period_days": days,
            "patterns_found": len(patterns),
            "patterns": patterns
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to analyze patterns: {str(e)}")


@router.get("/user/{user_id}/statistics")
def get_trigger_statistics(
    user_id: int,
    days: int = Query(30, ge=1),
    db: Session = Depends(get_db)
):
    """
    Get trigger statistics for a user.
    
    Args:
        user_id: ID of the user
        days: Analysis period in days
        db: Database session
    
    Returns:
        Trigger statistics
    """
    date_from = datetime.utcnow() - timedelta(days=days)
    
    triggers = db.query(Trigger).filter(
        Trigger.user_id == user_id,
        Trigger.is_active == "active"
    ).all()
    
    logs = db.query(TriggerLog).filter(
        TriggerLog.user_id == user_id,
        TriggerLog.occurred_at >= date_from
    ).all()
    
    trigger_types = {}
    for trigger in triggers:
        trigger_name = getattr(trigger.trigger_type, "value", trigger.trigger_type)
        trigger_types[trigger_name] = trigger_types.get(trigger_name, 0) + 1

    severity_rank = {"mild": 1, "moderate": 2, "severe": 3}
    most_severe_trigger = None
    if triggers:
        most_severe_trigger = max(
            (getattr(t.severity, "value", t.severity) for t in triggers),
            key=lambda value: severity_rank.get(value, 0),
        )
    
    return {
        "total_triggers": len(triggers),
        "incidents_this_period": len(logs),
        "average_incidents_per_day": round(len(logs) / days, 2),
        "trigger_types": trigger_types,
        "most_severe_trigger": most_severe_trigger,
        "period_days": days
    }
