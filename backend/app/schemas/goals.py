from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.goals import GoalCategory, GoalStatus


class GoalBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = None
    category: GoalCategory = GoalCategory.PERSONAL
    status: GoalStatus = GoalStatus.NOT_STARTED
    priority: int = Field(default=3, ge=1, le=5)
    progress: int = Field(default=0, ge=0, le=100)
    start_date: datetime | None = None
    target_date: datetime | None = None
    milestones: list[str] | None = None
    notes: str | None = None
    reminder_enabled: bool = True
    reminder_frequency: str = Field(default="weekly", max_length=50)


class GoalCreate(GoalBase):
    user_id: int = Field(..., gt=0)


class GoalUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    category: GoalCategory | None = None
    status: GoalStatus | None = None
    priority: int | None = Field(default=None, ge=1, le=5)
    progress: int | None = Field(default=None, ge=0, le=100)
    start_date: datetime | None = None
    target_date: datetime | None = None
    milestones: list[str] | None = None
    notes: str | None = None
    reminder_enabled: bool | None = None
    reminder_frequency: str | None = Field(default=None, max_length=50)


class GoalResponse(GoalBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    completed_date: datetime | None = None
    created_at: datetime
    updated_at: datetime | None = None


class GoalStatistics(BaseModel):
    total_goals: int
    completed_goals: int
    active_goals: int
    completion_rate: float
    average_progress: float
    category_breakdown: dict[str, dict[str, int]]
