from datetime import datetime
from typing import List, Optional

from beanie import Document
from pydantic import Field


class JournalDocument(Document):
    """MongoDB document model for journal entries."""
    user_id: int
    title: str
    content: str
    mood: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    is_private: bool = True
    is_archived: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Settings:
        name = "journals"

    def __repr__(self) -> str:
        return f"<JournalDocument id={self.id} title={self.title} user_id={self.user_id}>"
