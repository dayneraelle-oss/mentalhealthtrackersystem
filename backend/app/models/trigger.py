from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum as PyEnum
from app.core.database import Base


class TriggerType(str, PyEnum):
    """Type of trigger enum."""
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


class TriggerSeverity(str, PyEnum):
    """Trigger severity enum."""
    MILD = "mild"
    MODERATE = "moderate"
    SEVERE = "severe"


class Trigger(Base):
    __tablename__ = "triggers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Trigger details
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    trigger_type = Column(Enum(TriggerType), nullable=False)
    severity = Column(Enum(TriggerSeverity), default=TriggerSeverity.MODERATE)
    
    # Impact metrics
    impact_level = Column(Integer, nullable=False)  # 1-10 scale
    frequency = Column(String(100), nullable=True)  # How often it occurs
    
    # Response
    response = Column(Text, nullable=True)  # How user responds/copes
    coping_strategies = Column(Text, nullable=True)  # Recommended strategies
    effectiveness_score = Column(Float, nullable=True)  # 1-10 effectiveness
    
    # Patterns
    time_of_day = Column(String(50), nullable=True)  # e.g., morning, afternoon
    season = Column(String(50), nullable=True)  # e.g., winter, summer
    day_of_week = Column(String(50), nullable=True)
    
    # Status
    is_active = Column(String(50), default="active")  # active, resolved, monitoring
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_triggered = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="triggers")
    
    def __repr__(self):
        return f"<Trigger(id={self.id}, name='{self.name}', type={self.trigger_type}, severity={self.severity})>"


class TriggerLog(Base):
    """Track trigger incidents."""
    __tablename__ = "trigger_logs"

    id = Column(Integer, primary_key=True, index=True)
    trigger_id = Column(Integer, ForeignKey("triggers.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Incident details
    description = Column(Text, nullable=True)
    mood_before = Column(String(50), nullable=True)
    mood_after = Column(String(50), nullable=True)
    stress_level_before = Column(Integer, nullable=True)
    stress_level_after = Column(Integer, nullable=True)
    
    # Response details
    coping_strategy_used = Column(String(255), nullable=True)
    was_effective = Column(String(50), nullable=True)
    
    # Context
    location = Column(String(255), nullable=True)
    people_involved = Column(Text, nullable=True)
    environmental_factors = Column(Text, nullable=True)
    
    # Metadata
    occurred_at = Column(DateTime, nullable=False, index=True)
    logged_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<TriggerLog(trigger_id={self.trigger_id}, occurred_at={self.occurred_at})>"


class TriggerPattern(Base):
    """Analyze patterns in triggers."""
    __tablename__ = "trigger_patterns"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Pattern details
    pattern_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # Triggers involved
    triggers = Column(Text, nullable=False)  # JSON array of trigger IDs
    
    # Frequency
    occurrence_count = Column(Integer, default=0)
    confidence_score = Column(Float, nullable=True)  # 0-100 %
    
    # Analysis
    common_factors = Column(Text, nullable=True)  # JSON
    recommended_strategies = Column(Text, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_detected = Column(DateTime, nullable=True)
    
    def __repr__(self):
        return f"<TriggerPattern(id={self.id}, pattern='{self.pattern_name}')>"