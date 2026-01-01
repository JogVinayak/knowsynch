from datetime import datetime
from pydantic import BaseModel


class ProgressStats(BaseModel):
    """Schema for progress statistics"""
    total_study_sessions: int
    total_study_minutes: int
    total_flashcards: int
    flashcards_due_today: int
    tests_completed: int
    average_test_score: float
    current_streak_days: int


class DailyProgress(BaseModel):
    """Schema for daily progress"""
    date: datetime
    study_minutes: int
    flashcards_reviewed: int
    tests_completed: int
    techniques_used: dict[str, int]
