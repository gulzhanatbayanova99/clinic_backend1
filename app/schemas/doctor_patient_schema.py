from pydantic import BaseModel


class DoctorPatientCreate(BaseModel):
    doctor_id: int
    patient_id: int
    sessions_count: int


class DoctorPatientResponse(
    DoctorPatientCreate
):
    class Config:
        from_attributes = True