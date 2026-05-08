from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.models.patient_model import Patient

from app.schemas.patient_schema import (
    PatientCreate,
    PatientResponse
)

router = APIRouter(
    prefix="/api/patients",
    tags=["Patients"]
)


@router.post(
    "/",
    response_model=PatientResponse
)
async def create_patient(
    patient: PatientCreate,
    db: AsyncSession = Depends(get_db)
):
    new_patient = Patient(
        full_name=patient.full_name,
        email=patient.email,
        phone=patient.phone,
        specialization_id=patient.specialization_id
    )

    db.add(new_patient)

    await db.commit()

    await db.refresh(new_patient)

    return new_patient


@router.get(
    "/",
    response_model=list[PatientResponse]
)
async def get_patients(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Patient)
    )

    return result.scalars().all()