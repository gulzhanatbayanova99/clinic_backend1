from pydantic import BaseModel


class SpecializationCreate(BaseModel):
    name: str
    description: str
    patients_limit: int


class SpecializationResponse(
    SpecializationCreate
):
    id: int

    class Config:
        from_attributes = True