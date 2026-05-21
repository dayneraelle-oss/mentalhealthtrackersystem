from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional, List


class JournalBase(BaseModel):
    """Base journal schema."""
    title: Optional[str] = Field(None, max_length=255)
    content: str = Field(..., min_length=1)
    mood: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    is_private: bool = True


class JournalCreate(JournalBase):
    """Schema for creating a journal entry."""
    title: str = Field(..., min_length=1, max_length=255)
    user_id: int = Field(..., gt=0)


class JournalUpdate(BaseModel):
    """Schema for updating a journal entry."""
    title: Optional[str] = Field(None, max_length=255)
    content: Optional[str] = None
    mood: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    is_private: Optional[bool] = None


class JournalResponse(JournalBase):
    """Schema for journal response."""
    title: str
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class JournalPromptResponse(BaseModel):
    """Schema for journal prompt."""
    id: int
    prompt: str
    category: str | None = None

    model_config = ConfigDict(from_attributes=True)


class JournalPromptCreate(BaseModel):
    prompt: str = Field(..., min_length=1)
    category: str | None = None
    is_active: bool = True
