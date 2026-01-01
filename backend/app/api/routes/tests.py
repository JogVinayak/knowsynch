from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
from beanie import PydanticObjectId

from app.models.test import Test, TestResult, TestQuestion
from app.schemas.test import (
    TestCreate,
    TestAttempt
)

router = APIRouter()


@router.post("/", response_model=Test, status_code=201)
async def create_test(test: TestCreate):
    """Create a new test"""
    questions = [TestQuestion(**q.model_dump()) for q in test.questions]

    new_test = Test(
        title=test.title,
        category=test.category,
        time_limit_minutes=test.time_limit_minutes,
        questions=questions,
        questions_count=len(questions)
    )
    await new_test.insert()
    return new_test


@router.get("/", response_model=List[Test])
async def get_tests(skip: int = 0, limit: int = 100, category: Optional[str] = None):
    """Get all tests with optional filtering"""
    query = {}
    if category:
        query["category"] = category

    tests = await Test.find(query).skip(skip).limit(limit).to_list()
    return tests


@router.get("/{test_id}", response_model=Test)
async def get_test(test_id: PydanticObjectId):
    """Get a specific test with all questions"""
    test = await Test.get(test_id)
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")
    return test


@router.post("/{test_id}/attempt", response_model=TestResult, status_code=201)
async def submit_test_attempt(test_id: PydanticObjectId, attempt: TestAttempt):
    """Submit a test attempt and get results"""
    test = await Test.get(test_id)
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    # Calculate score
    correct_answers = 0
    total_questions = len(test.questions)

    for idx, question in enumerate(test.questions):
        user_answer = attempt.answers.get(idx)
        if user_answer == question.correct_answer:
            correct_answers += 1

    score = (correct_answers / total_questions * 100) if total_questions > 0 else 0

    result = TestResult(
        test_id=str(test.id),
        score=round(score, 2),
        total_questions=total_questions,
        correct_answers=correct_answers,
        answers=attempt.answers
    )
    await result.insert()

    return result


@router.get("/{test_id}/results", response_model=List[TestResult])
async def get_test_results(test_id: PydanticObjectId):
    """Get all results for a specific test"""
    test = await Test.get(test_id)
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    results = await TestResult.find({"test_id": str(test_id)}).to_list()
    return results


@router.delete("/{test_id}", status_code=204)
async def delete_test(test_id: PydanticObjectId):
    """Delete a test"""
    test = await Test.get(test_id)
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    await test.delete()
    return None
