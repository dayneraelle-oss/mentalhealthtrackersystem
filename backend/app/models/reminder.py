from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Enum, Time
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum as PyEnum
from app.core.database import Base


class ReminderFrequency(str, PyEnum):
    """Reminder frequency enum."""
    ONCE = "once"
    DAILY = "daily"
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class ReminderType(str, PyEnum):
    """Reminder type enum."""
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


class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Reminder details
    title = Column(String(255), nullable=False)
    description = Column(String(500), nullable=True)
    reminder_type = Column(Enum(ReminderType), default=ReminderType.CUSTOM, nullable=False)
    
    # Schedule
    scheduled_time = Column(String(5), nullable=False)  # HH:MM format
    frequency = Column(Enum(ReminderFrequency), default=ReminderFrequency.DAILY, nullable=False)
    
    # Status
    is_active = Column(Boolean, default=True)
    last_sent = Column(DateTime, nullable=True)
    next_send = Column(DateTime, nullable=True)
    
    # Details
    notification_method = Column(String(50), default="email")  # email, sms, push, in-app
    priority = Column(Integer, default=3)  # 1 (high) to 5 (low)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="reminders")
    
    def __repr__(self):
        return f"<Reminder(id={self.id}, title='{self.title}', frequency={self.frequency})>"


class ReminderLog(Base):
    """Track reminder history and sent status."""
    __tablename__ = "reminder_logs"

    id = Column(Integer, primary_key=True, index=True)
    reminder_id = Column(Integer, ForeignKey("reminders.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Status
    status = Column(String(50), nullable=False)  # sent, failed, pending, dismissed
    sent_at = Column(DateTime, default=datetime.utcnow)
    
    # Error tracking
    error_message = Column(String(500), nullable=True)
    
    # User interaction
    opened_at = Column(DateTime, nullable=True)
    clicked_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<ReminderLog(reminder_id={self.reminder_id}, status={self.status})>"