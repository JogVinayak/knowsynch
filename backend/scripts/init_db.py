"""
Database initialization script for KnowSynch MongoDB

This script creates sample data for testing the application.
Run with: python -m scripts.init_db
"""

import asyncio
from datetime import datetime, timedelta
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings
from app.models.study_session import StudySession
from app.models.flashcard import Flashcard
from app.models.test import Test, TestQuestion, TestResult


async def init_database():
    """Initialize database with sample data"""

    # Connect to MongoDB
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    database = client[settings.MONGODB_DB_NAME]

    # Initialize beanie
    await init_beanie(
        database=database,
        document_models=[StudySession, Flashcard, Test, TestResult]
    )

    print(f"Connected to MongoDB: {settings.MONGODB_URL}")
    print(f"Database: {settings.MONGODB_DB_NAME}")

    # Clear existing data (optional - comment out if you want to keep existing data)
    print("\nClearing existing collections...")
    await StudySession.delete_all()
    await Flashcard.delete_all()
    await Test.delete_all()
    await TestResult.delete_all()
    print("Collections cleared!")

    # Create sample study sessions
    print("\nCreating sample study sessions...")
    sessions = [
        StudySession(
            topic="Python FastAPI Basics",
            duration_minutes=45,
            technique="active_recall",
            completed=True,
            created_at=datetime.now() - timedelta(days=2)
        ),
        StudySession(
            topic="MongoDB Document Design",
            duration_minutes=60,
            technique="spaced_repetition",
            completed=True,
            created_at=datetime.now() - timedelta(days=1)
        ),
        StudySession(
            topic="React Hooks",
            duration_minutes=30,
            technique="active_recall",
            completed=False,
            created_at=datetime.now()
        ),
    ]

    for session in sessions:
        await session.insert()
    print(f"Created {len(sessions)} study sessions")

    # Create sample flashcards
    print("\nCreating sample flashcards...")
    flashcards = [
        Flashcard(
            question="What is FastAPI?",
            answer="A modern, fast web framework for building APIs with Python 3.7+",
            category="Python",
            difficulty="easy",
            next_review_date=datetime.now()
        ),
        Flashcard(
            question="What is spaced repetition?",
            answer="A learning technique that involves reviewing information at increasing intervals",
            category="Learning Techniques",
            difficulty="medium",
            next_review_date=datetime.now() + timedelta(days=3)
        ),
        Flashcard(
            question="What database does MongoDB use?",
            answer="MongoDB is a NoSQL document-oriented database",
            category="Database",
            difficulty="easy",
            next_review_date=datetime.now()
        ),
        Flashcard(
            question="What is the Goldilocks Principle in learning?",
            answer="The principle of finding the right level of difficulty - not too hard, not too easy",
            category="Learning Techniques",
            difficulty="hard",
            next_review_date=datetime.now() + timedelta(days=7)
        ),
    ]

    for flashcard in flashcards:
        await flashcard.insert()
    print(f"Created {len(flashcards)} flashcards")

    # Create sample tests
    print("\nCreating sample tests...")
    test1 = Test(
        title="Python Basics Quiz",
        category="Python",
        time_limit_minutes=30,
        questions=[
            TestQuestion(
                question="What is Python?",
                options=["A snake", "A programming language", "A database", "A framework"],
                correct_answer="A programming language"
            ),
            TestQuestion(
                question="Which keyword is used to define a function in Python?",
                options=["function", "def", "func", "define"],
                correct_answer="def"
            ),
            TestQuestion(
                question="What is the output of print(type([]))?",
                options=["<class 'list'>", "<class 'array'>", "<class 'dict'>", "<class 'tuple'>"],
                correct_answer="<class 'list'>"
            ),
        ],
        questions_count=3
    )
    await test1.insert()

    test2 = Test(
        title="Learning Techniques Assessment",
        category="Learning",
        time_limit_minutes=20,
        questions=[
            TestQuestion(
                question="What is active recall?",
                options=[
                    "Passive reading of notes",
                    "Actively retrieving information from memory",
                    "Listening to lectures",
                    "Highlighting text"
                ],
                correct_answer="Actively retrieving information from memory"
            ),
            TestQuestion(
                question="How does spaced repetition improve learning?",
                options=[
                    "By studying everything at once",
                    "By reviewing at increasing intervals",
                    "By avoiding difficult topics",
                    "By cramming before exams"
                ],
                correct_answer="By reviewing at increasing intervals"
            ),
        ],
        questions_count=2
    )
    await test2.insert()
    print(f"Created 2 tests")

    # Create sample test result
    print("\nCreating sample test result...")
    result = TestResult(
        test_id=str(test1.id),
        score=66.67,
        total_questions=3,
        correct_answers=2,
        time_taken_minutes=15,
        answers={0: "A programming language", 1: "def", 2: "<class 'array'>"}
    )
    await result.insert()
    print("Created 1 test result")

    print("\n✅ Database initialization complete!")
    print(f"\nCollections created in database '{settings.MONGODB_DB_NAME}':")
    print("  - study_sessions (3 documents)")
    print("  - flashcards (4 documents)")
    print("  - tests (2 documents)")
    print("  - test_results (1 document)")

    client.close()


if __name__ == "__main__":
    asyncio.run(init_database())
