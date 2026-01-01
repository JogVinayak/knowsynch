from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class TestQuestionBase(BaseModel):
    """Base schema for test question"""
    question: str
    options: List[str] = Field(min_length=2, max_length=6)
    correct_answer: str


class TestBase(BaseModel):
    """Base schema for test"""
    title: str
    category: str
    time_limit_minutes: Optional[int] = Field(None, gt=0)


class TestCreate(TestBase):
    """Schema for creating a test"""
    questions: List[TestQuestionBase]


class TestAttempt(BaseModel):
    """Schema for test attempt"""
    test_id: int
    answers: dict[int, str] = Field(description="Question ID to answer mapping")


class TestResult(BaseModel):
    """Schema for test result"""
    test_id: int
    score: float = Field(ge=0, le=100)
    total_questions: int
    correct_answers: int
    time_taken_minutes: Optional[int] = None
    completed_at: datetime


class Test(TestBase):
    """Schema for test response"""
    id: int
    user_id: int = 1
    questions_count: int
    created_at: datetime

    class Config:
        from_attributes = True
