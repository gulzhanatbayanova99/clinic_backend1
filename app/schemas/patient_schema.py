from pydantic import BaseModel


class PatientCreate(BaseModel):
    full_name: str
    email: str
    phone: str
    specialization_id: int


class PatientResponse(
    PatientCreate
):
    id: int

    class Config:
        from_attributes = True