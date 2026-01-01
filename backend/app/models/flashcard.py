from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import Field


class Flashcard(Document):
    """Flashcard MongoDB Document"""

    user_id: int = 1
    question: str
    answer: str
    category: str
    difficulty: str = Field(default="medium", pattern="^(easy|medium|hard)$")
    next_review_date: Optional[datetime] = None
    review_count: int = 0
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    class Settings:
        name = "flashcards"
        indexes = [
            "user_id",
            "category",
            "difficulty",
            "next_review_date",
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "question": "What is FastAPI?",
                "answer": "A modern, fast web framework for building APIs with Python",
                "category": "Python",
                "difficulty": "easy"
            }
        }
