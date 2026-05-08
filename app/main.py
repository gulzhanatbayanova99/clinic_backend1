from fastapi import FastAPI

from app.core.database import engine
from app.core.database import Base
from app.models.patient_model import Patient
from app.models.doctor_model import Doctor
from app.models.feedback_model import Feedback

from app.api.doctor_api import router as doctor_router
from app.api.patient_api import router as patient_router
from app.api.specialization_api import router as specialization_router
from app.models.doctor_patient_model import DoctorPatient
from app.api.doctor_patient_api import router as doctor_patient_router
from app.api.feedback_api import router as feedback_router
from app.api.statistics_api import router as statistics_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(doctor_router)
app.include_router(specialization_router)
app.include_router(statistics_router)
app.include_router(doctor_patient_router)
app.include_router(patient_router)
app.include_router(feedback_router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/")
def home():
    return {"message": "Clinic API is working"}