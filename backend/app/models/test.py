from datetime import datetime
from typing import Optional, List
from beanie import Document
from pydantic import BaseModel, Field


class TestQuestion(BaseModel):
    """Test question sub-document"""
    question: str
    options: List[str] = Field(min_length=2, max_length=6)
    correct_answer: str


class Test(Document):
    """Test MongoDB Document"""

    user_id: int = 1
    title: str
    category: str
    time_limit_minutes: Optional[int] = Field(None, gt=0)
    questions: List[TestQuestion]
    questions_count: int
    created_at: datetime = Field(default_factory=datetime.now)

    class Settings:
        name = "tests"
        indexes = [
            "user_id",
            "category",
            "created_at",
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Python Basics Quiz",
                "category": "Python",
                "time_limit_minutes": 30,
                "questions": [
                    {
                        "question": "What is Python?",
                        "options": ["A snake", "A programming language", "A framework", "A database"],
                        "correct_answer": "A programming language"
                    }
                ]
            }
        }


class TestResult(Document):
    """Test Result MongoDB Document"""

    test_id: str
    user_id: int = 1
    score: float = Field(ge=0, le=100)
    total_questions: int
    correct_answers: int
    time_taken_minutes: Optional[int] = None
    answers: dict = Field(default_factory=dict, description="Question index to answer mapping")
    completed_at: datetime = Field(default_factory=datetime.now)

    class Settings:
        name = "test_results"
        indexes = [
            "user_id",
            "test_id",
            "completed_at",
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "test_id": "507f1f77bcf86cd799439011",
                "score": 85.5,
                "total_questions": 10,
                "correct_answers": 9,
                "time_taken_minutes": 25
            }
        }
