from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class FlashcardBase(BaseModel):
    """Base schema for flashcard"""
    question: str
    answer: str
    category: str
    difficulty: Optional[str] = Field(default="medium", pattern="^(easy|medium|hard)$")


class FlashcardCreate(FlashcardBase):
    """Schema for creating a flashcard"""
    pass


class FlashcardUpdate(BaseModel):
    """Schema for updating a flashcard"""
    question: Optional[str] = None
    answer: Optional[str] = None
    category: Optional[str] = None
    difficulty: Optional[str] = Field(None, pattern="^(easy|medium|hard)$")


class FlashcardReview(BaseModel):
    """Schema for reviewing a flashcard"""
    ease_rating: int = Field(ge=1, le=5, description="Rating from 1 (hard) to 5 (easy)")


class Flashcard(FlashcardBase):
    """Schema for flashcard response"""
    id: int
    user_id: int = 1
    next_review_date: Optional[datetime] = None
    review_count: int = 0
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
