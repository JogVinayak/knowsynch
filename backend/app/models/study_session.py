from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import Field


class StudySession(Document):
    """Study Session MongoDB Document"""

    user_id: int = 1
    topic: str
    duration_minutes: int = Field(gt=0, description="Duration in minutes")
    technique: str = Field(
        description="Learning technique used: spaced_repetition, active_recall, etc."
    )
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    class Settings:
        name = "study_sessions"
        indexes = [
            "user_id",
            "technique",
            "created_at",
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Python FastAPI",
                "duration_minutes": 45,
                "technique": "active_recall",
                "completed": False
            }
        }
