from pydantic import BaseModel, ConfigDict, Field, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum


class MoodLevel(str, Enum):
    """Mood levels."""
    VERY_SAD = "very_sad"
    SAD = "sad"
    NEUTRAL = "neutral"
    HAPPY = "happy"
    VERY_HAPPY = "very_happy"


class Emotion(str, Enum):
    """Common emotions."""
    HOPEFUL = "hopeful"
    EXCITED = "excited"
    CALM = "calm"
    FRUSTRATED = "frustrated"
    LONELY = "lonely"
    CONFIDENT = "confident"
    OVERWHELMED = "overwhelmed"
    GRATEFUL = "grateful"
    ASHAMED = "ashamed"
    MOTIVATED = "motivated"
    ANXIOUS = "anxious"
    ANGRY = "angry"
    DEPRESSED = "depressed"
    CONFUSED = "confused"
    PEACEFUL = "peaceful"


class MoodBase(BaseModel):
    """Base mood schema with common fields."""
    mood_level: MoodLevel = Field(..., description="Overall mood level")
    emotion: Optional[Emotion] = Field(None, description="Specific emotion")
    stress_level: int = Field(..., ge=1, le=10, description="Stress level (1-10)")
    notes: Optional[str] = Field(None, max_length=1000, description="Additional notes")
    location: Optional[str] = Field(None, max_length=255, description="Where you are")
    activities: Optional[str] = Field(None, max_length=500, description="What you're doing")
    sleep_quality: Optional[int] = Field(None, ge=1, le=10, description="Sleep quality (1-10)")
    exercise_done: Optional[str] = Field(None, max_length=500, description="Exercise done today")
    
    @validator('stress_level')
    def validate_stress_level(cls, v):
        """Validate stress level is between 1 and 10."""
        if not (1 <= v <= 10):
            raise ValueError("Stress level must be between 1 and 10")
        return v
    
    @validator('sleep_quality')
    def validate_sleep_quality(cls, v):
        """Validate sleep quality is between 1 and 10."""
        if v is not None and not (1 <= v <= 10):
            raise ValueError("Sleep quality must be between 1 and 10")
        return v


class MoodCreate(MoodBase):
    """Schema for creating a mood entry."""
    user_id: int = Field(..., gt=0, description="ID of the user")


class MoodUpdate(BaseModel):
    """Schema for updating a mood entry."""
    mood_level: Optional[MoodLevel] = None
    emotion: Optional[Emotion] = None
    stress_level: Optional[int] = Field(None, ge=1, le=10)
    notes: Optional[str] = Field(None, max_length=1000)
    location: Optional[str] = Field(None, max_length=255)
    activities: Optional[str] = Field(None, max_length=500)
    sleep_quality: Optional[int] = Field(None, ge=1, le=10)
    exercise_done: Optional[str] = Field(None, max_length=500)
    
    @validator('stress_level')
    def validate_stress_level(cls, v):
        """Validate stress level is between 1 and 10."""
        if v is not None and not (1 <= v <= 10):
            raise ValueError("Stress level must be between 1 and 10")
        return v
    
    @validator('sleep_quality')
    def validate_sleep_quality(cls, v):
        """Validate sleep quality is between 1 and 10."""
        if v is not None and not (1 <= v <= 10):
            raise ValueError("Sleep quality must be between 1 and 10")
        return v


class MoodResponse(MoodBase):
    """Schema for mood response."""
    id: int = Field(..., description="Mood entry ID")
    user_id: int = Field(..., description="User ID")
    created_at: datetime = Field(..., description="When the mood was logged")
    updated_at: datetime = Field(..., description="When the mood was last updated")
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "user_id": 123,
                "mood_level": "happy",
                "emotion": "excited",
                "stress_level": 3,
                "notes": "Had a great day at work",
                "location": "Office",
                "activities": "Completed project presentation",
                "sleep_quality": 8,
                "exercise_done": "30 min run",
                "created_at": "2024-01-10T10:00:00",
                "updated_at": "2024-01-10T10:00:00",
            }
        }
    )

class MoodTrendData(BaseModel):
    """Schema for mood trend data."""
    date: str = Field(..., description="Date in YYYY-MM-DD format")
    mood_level: str = Field(..., description="Mood level on that day")
    average_stress: float = Field(..., description="Average stress level that day")
    entry_count: int = Field(..., description="Number of entries that day")


class MoodAnalytics(BaseModel):
    """Schema for mood analytics."""
    user_id: int = Field(..., description="User ID")
    period_days: int = Field(..., description="Analysis period in days")
    total_entries: int = Field(..., description="Total mood entries")
    average_stress: float = Field(..., description="Average stress level")
    most_common_mood: str = Field(..., description="Most frequently logged mood")
    most_common_emotion: Optional[str] = Field(None, description="Most frequently logged emotion")
    average_sleep_quality: Optional[float] = Field(None, description="Average sleep quality")
    trends: List[MoodTrendData] = Field(..., description="Mood trends over time")
    mood_distribution: dict = Field(..., description="Distribution of moods")


class DailySummary(BaseModel):
    """Schema for daily mood summary."""
    date: str = Field(..., description="Date in YYYY-MM-DD format")
    mood_count: int = Field(..., description="Number of mood entries")
    average_stress: float = Field(..., description="Average stress level")
    moods: List[MoodResponse] = Field(..., description="Mood entries for the day")


class MoodBulkCreateRequest(BaseModel):
    """Schema for creating multiple mood entries at once."""
    user_id: int = Field(..., gt=0, description="ID of the user")
    moods: List[MoodBase] = Field(..., min_items=1, description="List of moods to create")
