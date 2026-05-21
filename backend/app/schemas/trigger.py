from pydantic import BaseModel, ConfigDict, Field, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum


class TriggerType(str, Enum):
    """Type of trigger."""
    STRESSOR = "stressor"
    ACTIVITY = "activity"
    PERSON = "person"
    ENVIRONMENT = "environment"
    THOUGHT = "thought"
    WEATHER = "weather"
    TIME = "time"
    SUBSTANCE = "substance"
    PHYSICAL = "physical"
    OTHER = "other"


class TriggerSeverity(str, Enum):
    """Severity level of trigger."""
    MILD = "mild"
    MODERATE = "moderate"
    SEVERE = "severe"


class TriggerStatus(str, Enum):
    """Status of trigger management."""
    ACTIVE = "active"
    RESOLVED = "resolved"
    MONITORING = "monitoring"


class TimeOfDay(str, Enum):
    """Time of day."""
    MORNING = "morning"
    AFTERNOON = "afternoon"
    EVENING = "evening"
    NIGHT = "night"


class Season(str, Enum):
    """Season."""
    SPRING = "spring"
    SUMMER = "summer"
    FALL = "fall"
    WINTER = "winter"


class DayOfWeek(str, Enum):
    """Day of week."""
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"
    SUNDAY = "sunday"


class TriggerBase(BaseModel):
    """Base trigger schema with common fields."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of the trigger")
    description: Optional[str] = Field(None, description="Detailed description of the trigger")
    trigger_type: TriggerType = Field(..., description="Type of trigger")
    severity: TriggerSeverity = Field(default=TriggerSeverity.MODERATE, description="Severity level")
    impact_level: int = Field(..., ge=1, le=10, description="Impact level (1-10)")
    frequency: Optional[str] = Field(None, description="How often the trigger occurs")
    response: Optional[str] = Field(None, description="How you typically respond to this trigger")
    coping_strategies: Optional[str] = Field(None, description="Strategies that help cope with this trigger")
    effectiveness_score: Optional[float] = Field(None, ge=1, le=10, description="Effectiveness of coping (1-10)")
    time_of_day: Optional[TimeOfDay] = Field(None, description="Time of day when trigger occurs")
    season: Optional[Season] = Field(None, description="Season when trigger is most likely")
    day_of_week: Optional[DayOfWeek] = Field(None, description="Day of week when trigger occurs")
    is_active: str = Field(default="active", description="Current status of trigger management")
    
    @validator('impact_level')
    def validate_impact_level(cls, v):
        """Validate impact level is between 1 and 10."""
        if not (1 <= v <= 10):
            raise ValueError("Impact level must be between 1 and 10")
        return v


class TriggerCreate(TriggerBase):
    """Schema for creating a trigger."""
    user_id: int = Field(..., gt=0, description="ID of the user")


class TriggerUpdate(BaseModel):
    """Schema for updating a trigger."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    severity: Optional[TriggerSeverity] = None
    impact_level: Optional[int] = Field(None, ge=1, le=10)
    frequency: Optional[str] = None
    response: Optional[str] = None
    coping_strategies: Optional[str] = None
    effectiveness_score: Optional[float] = Field(None, ge=1, le=10)
    is_active: Optional[str] = None
    
    @validator('impact_level')
    def validate_impact_level(cls, v):
        """Validate impact level is between 1 and 10."""
        if v is not None and not (1 <= v <= 10):
            raise ValueError("Impact level must be between 1 and 10")
        return v


class TriggerResponse(TriggerBase):
    """Schema for trigger response."""
    id: int = Field(..., description="Trigger ID")
    user_id: int = Field(..., description="User ID")
    last_triggered: Optional[datetime] = Field(None, description="When the trigger was last logged")
    created_at: datetime = Field(..., description="When the trigger was created")
    updated_at: datetime = Field(..., description="When the trigger was last updated")
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "user_id": 123,
                "name": "Work deadlines",
                "description": "Feeling stressed about work deadlines",
                "trigger_type": "stressor",
                "severity": "severe",
                "impact_level": 8,
                "frequency": "weekly",
                "response": "Get anxious and procrastinate",
                "coping_strategies": "Break tasks into smaller steps, take breaks",
                "effectiveness_score": 7.5,
                "time_of_day": "afternoon",
                "season": None,
                "day_of_week": "monday",
                "is_active": "active",
                "last_triggered": "2024-01-10T14:00:00",
                "created_at": "2024-01-01T10:00:00",
                "updated_at": "2024-01-10T10:00:00",
            }
        }
    )

class TriggerLogBase(BaseModel):
    """Base trigger log schema."""
    description: Optional[str] = Field(None, max_length=1000, description="Description of the incident")
    mood_before: Optional[str] = Field(None, description="Mood before the trigger")
    mood_after: Optional[str] = Field(None, description="Mood after the trigger")
    stress_level_before: Optional[int] = Field(None, ge=1, le=10, description="Stress level before (1-10)")
    stress_level_after: Optional[int] = Field(None, ge=1, le=10, description="Stress level after (1-10)")
    coping_strategy_used: Optional[str] = Field(None, max_length=255, description="Which coping strategy was used")
    was_effective: Optional[str] = Field(None, description="Was the coping strategy effective")
    location: Optional[str] = Field(None, max_length=255, description="Where the trigger occurred")
    people_involved: Optional[str] = Field(None, max_length=500, description="Who was involved")
    environmental_factors: Optional[str] = Field(None, max_length=500, description="Environmental factors")


class TriggerLogCreate(TriggerLogBase):
    """Schema for creating a trigger log."""
    occurred_at: Optional[datetime] = Field(None, description="When the trigger occurred")
    
    @validator('stress_level_before', 'stress_level_after', pre=True, always=True)
    def validate_stress_levels(cls, v):
        """Validate stress levels are between 1 and 10."""
        if v is not None and not (1 <= v <= 10):
            raise ValueError("Stress level must be between 1 and 10")
        return v


class TriggerLogResponse(TriggerLogBase):
    """Schema for trigger log response."""
    id: int = Field(..., description="Log ID")
    trigger_id: int = Field(..., description="Trigger ID")
    user_id: int = Field(..., description="User ID")
    occurred_at: datetime = Field(..., description="When the trigger occurred")
    logged_at: datetime = Field(..., description="When the incident was logged")
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "trigger_id": 1,
                "user_id": 123,
                "description": "Had a major project deadline today",
                "mood_before": "anxious",
                "mood_after": "calm",
                "stress_level_before": 9,
                "stress_level_after": 5,
                "coping_strategy_used": "Break into smaller steps",
                "was_effective": "yes",
                "location": "Office",
                "people_involved": "Team members, Manager",
                "environmental_factors": "Noisy office, time pressure",
                "occurred_at": "2024-01-10T14:00:00",
                "logged_at": "2024-01-10T18:00:00",
            }
        }
    )

class TriggerPatternBase(BaseModel):
    """Base trigger pattern schema."""
    pattern_name: str = Field(..., min_length=1, max_length=255, description="Name of the pattern")
    description: Optional[str] = Field(None, description="Description of the pattern")
    triggers: List[int] = Field(..., min_items=1, description="IDs of triggers in this pattern")
    recommended_strategies: Optional[str] = Field(None, description="Recommended coping strategies")


class TriggerPatternResponse(TriggerPatternBase):
    """Schema for trigger pattern response."""
    id: int = Field(..., description="Pattern ID")
    user_id: int = Field(..., description="User ID")
    occurrence_count: int = Field(..., description="How many times this pattern occurred")
    confidence_score: Optional[float] = Field(None, ge=0, le=100, description="Confidence score (0-100%)")
    common_factors: Optional[str] = Field(None, description="Common factors in this pattern")
    created_at: datetime = Field(..., description="When pattern was created")
    updated_at: datetime = Field(..., description="When pattern was last updated")
    last_detected: Optional[datetime] = Field(None, description="When pattern was last detected")
    
    model_config = ConfigDict(from_attributes=True)


class TriggerStatistics(BaseModel):
    """Schema for trigger statistics."""
    total_triggers: int = Field(..., description="Total number of triggers")
    active_triggers: int = Field(..., description="Number of active triggers")
    incidents_this_period: int = Field(..., description="Number of incidents logged this period")
    average_incidents_per_day: float = Field(..., description="Average incidents per day")
    trigger_types: dict = Field(..., description="Count by trigger type")
    most_severe_trigger: Optional[TriggerSeverity] = Field(None, description="Most severe trigger")
    period_days: int = Field(..., description="Analysis period in days")


class TriggerAnalysis(BaseModel):
    """Schema for trigger analysis results."""
    user_id: int = Field(..., description="User ID")
    period_days: int = Field(..., description="Analysis period")
    patterns_found: int = Field(..., description="Number of patterns found")
    patterns: List[TriggerPatternResponse] = Field(..., description="Detected patterns")


class TriggerInsight(BaseModel):
    """Schema for trigger insight/recommendation."""
    trigger_id: int = Field(..., description="Trigger ID")
    insight_type: str = Field(..., description="Type of insight (trend, pattern, recommendation)")
    message: str = Field(..., description="Insight message")
    severity: TriggerSeverity = Field(..., description="Severity level")
    recommended_action: Optional[str] = Field(None, description="Recommended action to take")
    confidence: float = Field(..., ge=0, le=100, description="Confidence level (0-100%)")


class TriggerBulkCreateRequest(BaseModel):
    """Schema for creating multiple triggers at once."""
    user_id: int = Field(..., gt=0, description="ID of the user")
    triggers: List[TriggerBase] = Field(..., min_items=1, description="List of triggers to create")
