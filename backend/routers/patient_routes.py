
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Patient
from schemas import PatientCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_patient(
    data: PatientCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse", "receptionist"))
):

    patient = Patient(
        patient_number=f"MED-{uuid.uuid4().hex[:10].upper()}",
        **data.model_dump()
    )

    db.add(patient)
    db.commit()
    db.refresh(patient)

    return {
        "message": "Patient created successfully",
        "patient_id": str(patient.id)
    }


@router.get("/")
def get_patients(
    search: str = "",
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    query = db.query(Patient)

    if search:
        query = query.filter(
            Patient.first_name.ilike(f"%{search}%") |
            Patient.last_name.ilike(f"%{search}%") |
            Patient.patient_number.ilike(f"%{search}%")
        )

    return query.order_by(Patient.created_at.desc()).limit(100).all()


@router.get("/{patient_id}")
def get_patient(
    patient_id: uuid.UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    return patient


@router.put("/{patient_id}")
def update_patient(
    patient_id: uuid.UUID,
    data: PatientCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse", "receptionist"))
):

    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    for key, value in data.model_dump().items():
        setattr(patient, key, value)

    db.commit()
    db.refresh(patient)

    return {"message": "Patient updated successfully"}


@router.delete("/{patient_id}")
def delete_patient(
    patient_id: uuid.UUID,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin"))
):

    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    db.delete(patient)
    db.commit()

    return {"message": "Patient deleted successfully"}
