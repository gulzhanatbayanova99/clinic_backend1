from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from app.core.database import Base


class DoctorPatient(Base):
    __tablename__ = "doctor_patients"

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        primary_key=True
    )

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        primary_key=True
    )

    sessions_count = Column(Integer)