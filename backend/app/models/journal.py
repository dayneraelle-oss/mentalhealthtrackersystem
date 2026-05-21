from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Journal(Base):
    __tablename__ = "journals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Journal entry details
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    
    # Mood at time of writing
    mood = Column(String(50), nullable=True)
    
    # Tags and categories
    tags = Column(String(500), nullable=True)  # Comma-separated
    category = Column(String(100), nullable=True)  # e.g., 'Reflection', 'Gratitude', 'Goals'
    
    # Privacy settings
    is_private = Column(Boolean, default=True)
    is_archived = Column(Boolean, default=False)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="journals")
    
    def __repr__(self):
        return f"<Journal(id={self.id}, title='{self.title}', user_id={self.user_id})>"


class JournalPrompt(Base):
    """Daily writing prompts for journaling."""
    __tablename__ = "journal_prompts"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(Text, nullable=False)
    category = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<JournalPrompt(id={self.id}, prompt='{self.prompt[:50]}...')>"