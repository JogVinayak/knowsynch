from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime, timedelta
from beanie import PydanticObjectId

from app.models.flashcard import Flashcard
from app.schemas.flashcard import (
    FlashcardCreate,
    FlashcardUpdate,
    FlashcardReview
)

router = APIRouter()


@router.post("/", response_model=Flashcard, status_code=201)
async def create_flashcard(flashcard: FlashcardCreate):
    """Create a new flashcard"""
    new_flashcard = Flashcard(
        question=flashcard.question,
        answer=flashcard.answer,
        category=flashcard.category,
        difficulty=flashcard.difficulty,
        next_review_date=datetime.now()
    )
    await new_flashcard.insert()
    return new_flashcard


@router.get("/", response_model=List[Flashcard])
async def get_flashcards(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
    due_only: bool = False
):
    """Get all flashcards with optional filtering"""
    query = {}

    if category:
        query["category"] = category

    if due_only:
        query["next_review_date"] = {"$lte": datetime.now()}

    flashcards = await Flashcard.find(query).skip(skip).limit(limit).to_list()
    return flashcards


@router.get("/{flashcard_id}", response_model=Flashcard)
async def get_flashcard(flashcard_id: PydanticObjectId):
    """Get a specific flashcard"""
    flashcard = await Flashcard.get(flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    return flashcard


@router.put("/{flashcard_id}", response_model=Flashcard)
async def update_flashcard(flashcard_id: PydanticObjectId, flashcard_update: FlashcardUpdate):
    """Update a flashcard"""
    flashcard = await Flashcard.get(flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")

    update_data = flashcard_update.model_dump(exclude_unset=True)
    if update_data:
        update_data["updated_at"] = datetime.now()
        await flashcard.update({"$set": update_data})

    return await Flashcard.get(flashcard_id)


@router.post("/{flashcard_id}/review", response_model=Flashcard)
async def review_flashcard(flashcard_id: PydanticObjectId, review: FlashcardReview):
    """
    Review a flashcard and update next review date using spaced repetition
    ease_rating: 1-5 (1=hard, 5=easy)
    """
    flashcard = await Flashcard.get(flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")

    # Simple spaced repetition algorithm
    intervals = {
        1: 1,    # 1 day
        2: 3,    # 3 days
        3: 7,    # 1 week
        4: 14,   # 2 weeks
        5: 30    # 1 month
    }

    days_to_add = intervals.get(review.ease_rating, 7)
    next_review = datetime.now() + timedelta(days=days_to_add)

    await flashcard.update({
        "$set": {
            "next_review_date": next_review,
            "updated_at": datetime.now()
        },
        "$inc": {"review_count": 1}
    })

    return await Flashcard.get(flashcard_id)


@router.delete("/{flashcard_id}", status_code=204)
async def delete_flashcard(flashcard_id: PydanticObjectId):
    """Delete a flashcard"""
    flashcard = await Flashcard.get(flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")

    await flashcard.delete()
    return None
