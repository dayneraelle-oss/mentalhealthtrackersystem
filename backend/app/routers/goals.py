import json
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.goals import GoalStatus
from app.models.goals import Goal
from app.schemas.goals import GoalCreate, GoalResponse, GoalStatistics, GoalUpdate
from app.services.goal_service import goal_service


router = APIRouter()


def _serialize_goal(goal: Goal) -> dict:
    return {
        "id": goal.id,
        "user_id": goal.user_id,
        "title": goal.title,
        "description": goal.description,
        "category": goal.category,
        "status": goal.status,
        "priority": goal.priority,
        "progress": goal.progress,
        "start_date": goal.start_date,
        "target_date": goal.target_date,
        "completed_date": goal.completed_date,
        "milestones": json.loads(goal.milestones) if goal.milestones else None,
        "notes": goal.notes,
        "reminder_enabled": goal.reminder_enabled,
        "reminder_frequency": goal.reminder_frequency,
        "created_at": goal.created_at,
        "updated_at": goal.updated_at,
    }


@router.post("/", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
def create_goal(goal: GoalCreate, db: Session = Depends(get_db)):
    db_goal = Goal(
        user_id=goal.user_id,
        title=goal.title,
        description=goal.description,
        category=goal.category,
        status=goal.status,
        priority=goal.priority,
        progress=goal.progress,
        start_date=goal.start_date,
        target_date=goal.target_date,
        milestones=json.dumps(goal.milestones) if goal.milestones else None,
        notes=goal.notes,
        reminder_enabled=goal.reminder_enabled,
        reminder_frequency=goal.reminder_frequency,
    )
    db.add(db_goal)
    db.commit()
    db.refresh(db_goal)
    return _serialize_goal(db_goal)


@router.get("/", response_model=list[GoalResponse])
def list_goals(
    user_id: int = Query(..., gt=0),
    status_filter: str | None = Query(default=None, alias="status"),
    db: Session = Depends(get_db),
):
    goals = goal_service.get_user_goals(user_id=user_id, db=db, status=status_filter)
    return [_serialize_goal(goal) for goal in goals]


@router.get("/{goal_id}", response_model=GoalResponse)
def get_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.query(Goal).filter(Goal.id == goal_id).first()
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    return _serialize_goal(goal)


@router.put("/{goal_id}", response_model=GoalResponse)
def update_goal(goal_id: int, goal_update: GoalUpdate, db: Session = Depends(get_db)):
    goal = db.query(Goal).filter(Goal.id == goal_id).first()
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")

    updates = goal_update.model_dump(exclude_unset=True)
    if "milestones" in updates:
        updates["milestones"] = json.dumps(updates["milestones"]) if updates["milestones"] else None

    for field_name, value in updates.items():
        setattr(goal, field_name, value)

    if goal.progress == 100 and goal.completed_date is None:
        goal.completed_date = datetime.utcnow()
        goal.status = GoalStatus.COMPLETED
    elif goal.progress < 100 and goal.status == GoalStatus.COMPLETED:
        goal.completed_date = None

    goal.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(goal)
    return _serialize_goal(goal)


@router.delete("/{goal_id}")
def delete_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.query(Goal).filter(Goal.id == goal_id).first()
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    db.delete(goal)
    db.commit()
    return {"message": "Goal deleted successfully"}


@router.get("/user/{user_id}/statistics", response_model=GoalStatistics)
def get_goal_statistics(user_id: int, db: Session = Depends(get_db)):
    return goal_service.get_goal_statistics(user_id=user_id, db=db)
