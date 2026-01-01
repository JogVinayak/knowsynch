from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class StudySessionBase(BaseModel):
    """Base schema for study session"""
    topic: str
    duration_minutes: int = Field(gt=0, description="Duration in minutes")
    technique: str = Field(
        description="Learning technique used: spaced_repetition, active_recall, etc."
    )


class StudySessionCreate(StudySessionBase):
    """Schema for creating a study session"""
    pass


class StudySessionUpdate(BaseModel):
    """Schema for updating a study session"""
    topic: Optional[str] = None
    duration_minutes: Optional[int] = Field(None, gt=0)
    technique: Optional[str] = None
    completed: Optional[bool] = None


class StudySession(StudySessionBase):
    """Schema for study session response"""
    id: int
    user_id: int = 1
    completed: bool = False
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
