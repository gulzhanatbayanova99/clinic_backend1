from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import select
from sqlalchemy import func

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.models.doctor_model import Doctor
from app.models.patient_model import Patient
from app.models.feedback_model import Feedback
from app.models.doctor_patient_model import DoctorPatient

router = APIRouter(
    prefix="/api/doctors/statistics",
    tags=["Statistics"]
)


@router.get("/")
async def get_statistics(
    db: AsyncSession = Depends(get_db)
):
    total_doctors = await db.scalar(
        select(func.count(Doctor.id))
    )

    total_patients = await db.scalar(
        select(func.count(Patient.id))
    )

    total_sessions = await db.scalar(
        select(func.sum(
            DoctorPatient.sessions_count
        ))
    )

    average_rating = await db.scalar(
        select(func.avg(Feedback.rating))
    )

    approved_feedbacks = await db.scalar(
        select(func.count(Feedback.id))
        .where(Feedback.status == "approved")
    )

    total_feedbacks = await db.scalar(
        select(func.count(Feedback.id))
    )

    approval_percentage = 0

    if total_feedbacks and total_feedbacks > 0:
        approval_percentage = (
            approved_feedbacks /
            total_feedbacks
        ) * 100

    return {
        "total_doctors": total_doctors,
        "total_patients": total_patients,
        "total_sessions": total_sessions,
        "average_rating": average_rating,
        "approved_feedbacks": approved_feedbacks,
        "total_feedbacks": total_feedbacks,
        "approval_percentage": approval_percentage
    }