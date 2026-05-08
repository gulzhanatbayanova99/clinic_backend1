from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.models.doctor_patient_model import DoctorPatient

from app.schemas.doctor_patient_schema import (
    DoctorPatientCreate,
    DoctorPatientResponse
)

router = APIRouter(
    prefix="/api/doctor-patients",
    tags=["Doctor Patients"]
)


@router.post(
    "/",
    response_model=DoctorPatientResponse
)
async def create_relation(
    relation: DoctorPatientCreate,
    db: AsyncSession = Depends(get_db)
):
    new_relation = DoctorPatient(
        doctor_id=relation.doctor_id,
        patient_id=relation.patient_id,
        sessions_count=relation.sessions_count
    )

    db.add(new_relation)

    await db.commit()

    await db.refresh(new_relation)

    return new_relation


@router.get(
    "/",
    response_model=list[DoctorPatientResponse]
)
async def get_relations(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(DoctorPatient)
    )

    return result.scalars().all()