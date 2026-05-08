from pydantic import BaseModel


class DoctorCreate(BaseModel):
    full_name: str
    experience_years: int
    status: str
    consultation_fee: int


class DoctorResponse(DoctorCreate):
    id: int

    class Config:
        from_attributes = True