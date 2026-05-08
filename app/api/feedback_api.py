from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.models.feedback_model import Feedback

from app.schemas.feedback_schema import (
    FeedbackCreate,
    FeedbackResponse
)

router = APIRouter(
    prefix="/api/feedbacks",
    tags=["Feedbacks"]
)


@router.post(
    "/",
    response_model=FeedbackResponse
)
async def create_feedback(
    feedback: FeedbackCreate,
    db: AsyncSession = Depends(get_db)
):
    new_feedback = Feedback(
        doctor_id=feedback.doctor_id,
        title=feedback.title,
        rating=feedback.rating,
        status=feedback.status,
        text=feedback.text,
        word_count=feedback.word_count
    )

    db.add(new_feedback)

    await db.commit()

    await db.refresh(new_feedback)

    return new_feedback


@router.get(
    "/",
    response_model=list[FeedbackResponse]
)
async def get_feedbacks(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Feedback)
    )

    return result.scalars().all()