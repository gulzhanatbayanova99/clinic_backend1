from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Query

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.doctor_model import Doctor

from app.schemas.doctor_schema import (
    DoctorCreate,
    DoctorResponse
)

from app.core.database import get_db


router = APIRouter(
    prefix="/api/doctors",
    tags=["Doctors"]
)


@router.post(
    "/",
    response_model=DoctorResponse
)
async def create_doctor(
    doctor: DoctorCreate,
    db: AsyncSession = Depends(get_db)
):
    new_doctor = Doctor(
        full_name=doctor.full_name,
        experience_years=doctor.experience_years,
        status=doctor.status,
        consultation_fee=doctor.consultation_fee
    )

    db.add(new_doctor)

    await db.commit()

    await db.refresh(new_doctor)

    return new_doctor


@router.get(
    "/",
    response_model=list[DoctorResponse]
)
async def get_doctors(
    status: str = Query(None),
    db: AsyncSession = Depends(get_db)
):
    query = select(Doctor)

    if status:
        query = query.where(
            Doctor.status == status
        )

    result = await db.execute(query)

    doctors = result.scalars().all()

    return doctors


@router.delete("/{doctor_id}")
async def delete_doctor(
    doctor_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Doctor).where(
            Doctor.id == doctor_id
        )
    )

    doctor = result.scalar_one_or_none()

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    await db.delete(doctor)

    await db.commit()

    return {
        "message": "Doctor deleted"
    }