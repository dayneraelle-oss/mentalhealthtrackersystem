from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum as PyEnum
from app.core.database import Base


class MoodLevel(str, PyEnum):
    """Mood levels enum."""
    VERY_SAD = "very_sad"
    SAD = "sad"
    NEUTRAL = "neutral"
    HAPPY = "happy"
    VERY_HAPPY = "very_happy"


class Emotion(str, PyEnum):
    """Common emotions enum."""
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


class Mood(Base):
    __tablename__ = "moods"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Mood data
    mood_level = Column(Enum(MoodLevel), nullable=False)
    emotion = Column(Enum(Emotion), nullable=True)
    stress_level = Column(Integer, nullable=False)  # 1-10 scale
    
    # Additional context
    notes = Column(Text, nullable=True)
    location = Column(String(255), nullable=True)
    activities = Column(String(500), nullable=True)
    sleep_quality = Column(Integer, nullable=True)  # 1-10 scale
    exercise_done = Column(String(500), nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="moods")
    
    def __repr__(self):
        return f"<Mood(id={self.id}, user_id={self.user_id}, mood={self.mood_level}, stress={self.stress_level})>"


class MoodHistory(Base):
    """Track historical mood data for analytics."""
    __tablename__ = "mood_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    mood_id = Column(Integer, ForeignKey("moods.id"), nullable=False)
    
    # Average values for the day
    average_mood = Column(Float, nullable=False)
    average_stress = Column(Float, nullable=False)
    total_entries = Column(Integer, default=1)
    
    date = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<MoodHistory(date={self.date}, avg_mood={self.average_mood}, avg_stress={self.average_stress})>"