from fastapi import APIRouter
from datetime import datetime, timedelta
from typing import List

from app.schemas.progress import ProgressStats, DailyProgress
from app.models.study_session import StudySession
from app.models.flashcard import Flashcard
from app.models.test import TestResult

router = APIRouter()


@router.get("/stats", response_model=ProgressStats)
async def get_progress_stats():
    """Get overall progress statistics"""

    # Count total study sessions and minutes
    all_sessions = await StudySession.find_all().to_list()
    total_sessions = len(all_sessions)
    total_minutes = sum(s.duration_minutes for s in all_sessions)

    # Count flashcards
    total_flashcards = await Flashcard.count()
    now = datetime.now()
    flashcards_due = await Flashcard.find(
        {"next_review_date": {"$lte": now}}
    ).count()

    # Calculate test statistics
    all_results = await TestResult.find_all().to_list()
    total_tests = len(all_results)
    avg_score = (
        sum(r.score for r in all_results) / total_tests
        if total_tests > 0 else 0
    )

    # Calculate streak (consecutive days with sessions)
    streak = 0
    if all_sessions:
        dates = sorted(
            set(s.created_at.date() for s in all_sessions),
            reverse=True
        )
        today = datetime.now().date()
        if dates and dates[0] >= today - timedelta(days=1):
            streak = 1
            for i in range(len(dates) - 1):
                if (dates[i] - dates[i + 1]).days == 1:
                    streak += 1
                else:
                    break

    return ProgressStats(
        total_study_sessions=total_sessions,
        total_study_minutes=total_minutes,
        total_flashcards=total_flashcards,
        flashcards_due_today=flashcards_due,
        tests_completed=total_tests,
        average_test_score=round(avg_score, 2),
        current_streak_days=streak
    )


@router.get("/daily", response_model=List[DailyProgress])
async def get_daily_progress(days: int = 7):
    """Get daily progress for the last N days"""

    daily_data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    for i in range(days):
        current_date = start_date + timedelta(days=i)
        date_start = current_date.replace(hour=0, minute=0, second=0, microsecond=0)
        date_end = date_start + timedelta(days=1)

        # Get sessions for this day
        day_sessions = await StudySession.find(
            {
                "created_at": {
                    "$gte": date_start,
                    "$lt": date_end
                }
            }
        ).to_list()

        study_minutes = sum(s.duration_minutes for s in day_sessions)

        # Count flashcards reviewed
        flashcards_reviewed = await Flashcard.find(
            {
                "updated_at": {
                    "$gte": date_start,
                    "$lt": date_end
                }
            }
        ).count()

        # Count tests completed
        tests_completed = await TestResult.find(
            {
                "completed_at": {
                    "$gte": date_start,
                    "$lt": date_end
                }
            }
        ).count()

        # Count techniques used
        techniques = {}
        for session in day_sessions:
            technique = session.technique
            techniques[technique] = techniques.get(technique, 0) + 1

        daily_data.append(
            DailyProgress(
                date=current_date,
                study_minutes=study_minutes,
                flashcards_reviewed=flashcards_reviewed,
                tests_completed=tests_completed,
                techniques_used=techniques
            )
        )

    return daily_data
