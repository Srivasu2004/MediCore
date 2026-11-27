
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from database import Base, engine
import models  # Import all SQLAlchemy models
from routers import (
    auth_routes,
    patient_routes,
    provider_routes,
    appointment_routes,
    encounter_routes,
    laboratory_routes,
    billing_routes,
    consent_routes
)

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    print("Registered tables:")
    print(list(Base.metadata.tables.keys()))

    yield


app = FastAPI(
    title="MediCore Healthcare API",
    description="Healthcare Management System API",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"]
)

app.include_router(auth_routes.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(patient_routes.router, prefix="/api/patients", tags=["Patients"])
app.include_router(provider_routes.router, prefix="/api/providers", tags=["Providers"])
app.include_router(appointment_routes.router, prefix="/api/appointments", tags=["Appointments"])
app.include_router(encounter_routes.router, prefix="/api/encounters", tags=["Encounters"])
app.include_router(laboratory_routes.router, prefix="/api/laboratory", tags=["Laboratory"])
app.include_router(billing_routes.router, prefix="/api/billing", tags=["Billing"])
app.include_router(consent_routes.router, prefix="/api/consents", tags=["Consent"])


@app.get("/")
def root():
    return {
        "message": "Welcome to MediCore API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
from sqlalchemy.orm import Session
from fastapi import Depends
from database import get_db
from auth import get_current_user
from services.analytics import get_dashboard_statistics


@app.get("/api/analytics/dashboard")
def dashboard_analytics(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return get_dashboard_statistics(db)