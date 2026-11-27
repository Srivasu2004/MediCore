
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Encounter, Patient, Provider
from schemas import EncounterCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_encounter(
    data: EncounterCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor"))
):

    patient = db.query(Patient).filter(
        Patient.id == data.patient_id
    ).first()

    provider = db.query(Provider).filter(
        Provider.id == data.provider_id
    ).first()

    if not patient or not provider:
        raise HTTPException(404, "Patient or provider not found")

    encounter = Encounter(**data.model_dump())

    db.add(encounter)
    db.commit()
    db.refresh(encounter)

    return {
        "message": "Encounter created",
        "encounter_id": str(encounter.id)
    }


@router.get("/")
def list_encounters(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(Encounter).order_by(
        Encounter.encounter_date.desc()
    ).all()


@router.get("/{encounter_id}")
def get_encounter(
    encounter_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    encounter = db.query(Encounter).filter(
        Encounter.id == encounter_id
    ).first()

    if not encounter:
        raise HTTPException(404, "Encounter not found")

    return encounter
