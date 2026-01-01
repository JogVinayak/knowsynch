from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from beanie import PydanticObjectId

from app.models.study_session import StudySession
from app.schemas.study_session import (
    StudySessionCreate,
    StudySessionUpdate
)

router = APIRouter()


@router.post("/", response_model=StudySession, status_code=201)
async def create_study_session(session: StudySessionCreate):
    """Create a new study session"""
    new_session = StudySession(
        topic=session.topic,
        duration_minutes=session.duration_minutes,
        technique=session.technique
    )
    await new_session.insert()
    return new_session


@router.get("/", response_model=List[StudySession])
async def get_study_sessions(skip: int = 0, limit: int = 100):
    """Get all study sessions"""
    sessions = await StudySession.find_all().skip(skip).limit(limit).to_list()
    return sessions


@router.get("/{session_id}", response_model=StudySession)
async def get_study_session(session_id: PydanticObjectId):
    """Get a specific study session"""
    session = await StudySession.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Study session not found")
    return session


@router.put("/{session_id}", response_model=StudySession)
async def update_study_session(session_id: PydanticObjectId, session_update: StudySessionUpdate):
    """Update a study session"""
    session = await StudySession.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Study session not found")

    update_data = session_update.model_dump(exclude_unset=True)
    if update_data:
        update_data["updated_at"] = datetime.now()
        await session.update({"$set": update_data})

    return await StudySession.get(session_id)


@router.delete("/{session_id}", status_code=204)
async def delete_study_session(session_id: PydanticObjectId):
    """Delete a study session"""
    session = await StudySession.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Study session not found")

    await session.delete()
    return None
