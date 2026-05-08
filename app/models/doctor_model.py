from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)

    experience_years = Column(Integer)

    status = Column(String)

    consultation_fee = Column(Integer)