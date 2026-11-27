
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Consent, Patient
from schemas import ConsentCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_consent(
    data: ConsentCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse"))
):

    patient = db.query(Patient).filter(
        Patient.id == data.patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    consent = Consent(
        **data.model_dump(),
        granted_at=datetime.now(timezone.utc).replace(tzinfo=None)
        if data.is_granted else None
    )

    db.add(consent)
    db.commit()
    db.refresh(consent)

    return {
        "message": "Consent recorded",
        "consent_id": str(consent.id)
    }


@router.get("/")
def list_consents(
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse"))
):

    return db.query(Consent).all()


@router.patch("/{consent_id}")
def update_consent(
    consent_id: str,
    granted: bool,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse"))
):

    consent = db.query(Consent).filter(
        Consent.id == consent_id
    ).first()

    if not consent:
        raise HTTPException(404, "Consent not found")

    consent.is_granted = granted
    consent.granted_at = (
        datetime.now(timezone.utc).replace(tzinfo=None)
        if granted else None
    )

    db.commit()

    return {"message": "Consent updated"}
