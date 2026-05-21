from pydantic import BaseModel, ConfigDict, Field, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum


class ReminderFrequency(str, Enum):
    """Reminder frequency options."""
    ONCE = "once"
    DAILY = "daily"
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class ReminderType(str, Enum):
    """Reminder type options."""
    WELLNESS = "wellness"
    MEDICATION = "medication"
    APPOINTMENT = "appointment"
    GOAL = "goal"
    EXERCISE = "exercise"
    HYDRATION = "hydration"
    SLEEP = "sleep"
    MEDITATION = "meditation"
    JOURNALING = "journaling"
    CUSTOM = "custom"


class NotificationMethod(str, Enum):
    """Notification delivery methods."""
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"
    IN_APP = "in-app"


class ReminderBase(BaseModel):
    """Base reminder schema with common fields."""
    title: str = Field(..., min_length=1, max_length=255, description="Reminder title")
    description: Optional[str] = Field(None, max_length=500, description="Reminder description")
    reminder_type: ReminderType = Field(default=ReminderType.CUSTOM, description="Type of reminder")
    scheduled_time: str = Field(..., pattern=r"^([0-1][0-9]|2[0-3]):[0-5][0-9]$", description="Time in HH:MM format")
    frequency: ReminderFrequency = Field(default=ReminderFrequency.DAILY, description="How often the reminder repeats")
    is_active: bool = Field(default=True, description="Whether the reminder is active")
    notification_method: str = Field(default="email", description="How to send the notification")
    priority: int = Field(default=3, ge=1, le=5, description="Priority level (1=high, 5=low)")
    
    @validator('scheduled_time')
    def validate_time_format(cls, v):
        """Validate time is in HH:MM format."""
        try:
            parts = v.split(':')
            if len(parts) != 2:
                raise ValueError
            hour = int(parts[0])
            minute = int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError
        except (ValueError, AttributeError):
            raise ValueError("Time must be in HH:MM format (00:00 to 23:59)")
        return v


class ReminderCreate(ReminderBase):
    """Schema for creating a reminder."""
    user_id: int = Field(..., gt=0, description="ID of the user")


class ReminderUpdate(BaseModel):
    """Schema for updating a reminder."""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=500)
    scheduled_time: Optional[str] = Field(None, pattern=r"^([0-1][0-9]|2[0-3]):[0-5][0-9]$")
    frequency: Optional[ReminderFrequency] = None
    is_active: Optional[bool] = None
    notification_method: Optional[str] = None
    priority: Optional[int] = Field(None, ge=1, le=5)
    
    @validator('scheduled_time')
    def validate_time_format(cls, v):
        """Validate time is in HH:MM format."""
        if v is None:
            return v
        try:
            parts = v.split(':')
            if len(parts) != 2:
                raise ValueError
            hour = int(parts[0])
            minute = int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError
        except (ValueError, AttributeError):
            raise ValueError("Time must be in HH:MM format (00:00 to 23:59)")
        return v


class ReminderResponse(ReminderBase):
    """Schema for reminder response."""
    id: int = Field(..., description="Reminder ID")
    user_id: int = Field(..., description="User ID")
    last_sent: Optional[datetime] = Field(None, description="When the reminder was last sent")
    next_send: Optional[datetime] = Field(None, description="When the reminder will be sent next")
    created_at: datetime = Field(..., description="When the reminder was created")
    updated_at: datetime = Field(..., description="When the reminder was last updated")
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "user_id": 123,
                "title": "Morning meditation",
                "description": "Start your day with 10 minutes of meditation",
                "reminder_type": "meditation",
                "scheduled_time": "07:00",
                "frequency": "daily",
                "is_active": True,
                "notification_method": "push",
                "priority": 1,
                "last_sent": "2024-01-10T07:00:00",
                "next_send": "2024-01-11T07:00:00",
                "created_at": "2024-01-01T10:00:00",
                "updated_at": "2024-01-10T10:00:00",
            }
        }
    )

class ReminderLogBase(BaseModel):
    """Base reminder log schema."""
    status: str = Field(..., description="Status of reminder (sent, failed, pending, dismissed)")
    error_message: Optional[str] = Field(None, max_length=500, description="Error message if failed")


class ReminderLogCreate(ReminderLogBase):
    """Schema for creating a reminder log."""
    reminder_id: int = Field(..., gt=0, description="ID of the reminder")
    user_id: int = Field(..., gt=0, description="ID of the user")


class ReminderLogResponse(ReminderLogBase):
    """Schema for reminder log response."""
    id: int = Field(..., description="Log ID")
    reminder_id: int = Field(..., description="Reminder ID")
    user_id: int = Field(..., description="User ID")
    sent_at: datetime = Field(..., description="When the reminder was sent")
    opened_at: Optional[datetime] = Field(None, description="When the reminder was opened")
    clicked_at: Optional[datetime] = Field(None, description="When the reminder was clicked")
    
    model_config = ConfigDict(from_attributes=True)


class ReminderStatistics(BaseModel):
    """Schema for reminder statistics."""
    total_reminders: int = Field(..., description="Total number of reminders")
    active_reminders: int = Field(..., description="Number of active reminders")
    total_sent: int = Field(..., description="Total reminders sent")
    success_rate: float = Field(..., description="Percentage of successfully sent reminders")
    failed_count: int = Field(..., description="Number of failed reminders")
    average_response_time: Optional[float] = Field(None, description="Average time to open reminder")


class UpcomingReminderResponse(BaseModel):
    """Schema for upcoming reminders."""
    user_id: int = Field(..., description="User ID")
    lookup_period_hours: int = Field(..., description="Hours to look ahead")
    count: int = Field(..., description="Number of upcoming reminders")
    reminders: List[ReminderResponse] = Field(..., description="List of upcoming reminders")


class ReminderBulkCreateRequest(BaseModel):
    """Schema for creating multiple reminders at once."""
    user_id: int = Field(..., gt=0, description="ID of the user")
    reminders: List[ReminderBase] = Field(..., min_items=1, description="List of reminders to create")
