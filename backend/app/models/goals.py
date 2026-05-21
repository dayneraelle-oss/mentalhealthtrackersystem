from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum as PyEnum
from app.core.database import Base


class GoalStatus(str, PyEnum):
    """Goal status enum."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ABANDONED = "abandoned"
    ON_HOLD = "on_hold"


class GoalCategory(str, PyEnum):
    """Goal categories enum."""
    HEALTH = "health"
    MENTAL = "mental"
    PERSONAL = "personal"
    SOCIAL = "social"
    CAREER = "career"
    FINANCIAL = "financial"
    EDUCATION = "education"
    HOBBIES = "hobbies"


class Goal(Base):
    __tablename__ = "goals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Goal details
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(Enum(GoalCategory), nullable=False)
    
    # Goal tracking
    status = Column(Enum(GoalStatus), default=GoalStatus.NOT_STARTED, nullable=False)
    priority = Column(Integer, default=3)  # 1 (high) to 5 (low)
    progress = Column(Integer, default=0)  # 0-100 percentage
    
    # Dates
    start_date = Column(DateTime, nullable=True)
    target_date = Column(DateTime, nullable=True)
    completed_date = Column(DateTime, nullable=True)
    
    # Details
    milestones = Column(Text, nullable=True)  # JSON or comma-separated
    notes = Column(Text, nullable=True)
    
    # Reminder settings
    reminder_enabled = Column(Boolean, default=True)
    reminder_frequency = Column(String(50), default="weekly")  # daily, weekly, monthly
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="goals")
    
    def __repr__(self):
        return f"<Goal(id={self.id}, title='{self.title}', status={self.status}, progress={self.progress}%)>"


class GoalMilestone(Base):
    """Track milestones for goals."""
    __tablename__ = "goal_milestones"

    id = Column(Integer, primary_key=True, index=True)
    goal_id = Column(Integer, ForeignKey("goals.id"), nullable=False)
    
    # Milestone details
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # Status
    is_completed = Column(Boolean, default=False)
    completed_date = Column(DateTime, nullable=True)
    
    # Order
    order = Column(Integer, default=0)
    target_date = Column(DateTime, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<GoalMilestone(id={self.id}, title='{self.title}', completed={self.is_completed})>"