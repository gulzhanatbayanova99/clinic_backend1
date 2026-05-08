from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.models.specialization_model import Specialization

from app.schemas.specialization_schema import (
    SpecializationCreate,
    SpecializationResponse
)

router = APIRouter(
    prefix="/api/specializations",
    tags=["Specializations"]
)


@router.post(
    "/",
    response_model=SpecializationResponse
)
async def create_specialization(
    specialization: SpecializationCreate,
    db: AsyncSession = Depends(get_db)
):
    new_specialization = Specialization(
        name=specialization.name,
        description=specialization.description,
        patients_limit=specialization.patients_limit
    )

    db.add(new_specialization)

    await db.commit()

    await db.refresh(new_specialization)

    return new_specialization


@router.get(
    "/",
    response_model=list[SpecializationResponse]
)
async def get_specializations(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Specialization)
    )

    return result.scalars().all()