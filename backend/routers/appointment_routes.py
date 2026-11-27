
import uuid
from datetime import timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Appointment, Patient, Provider
from schemas import AppointmentCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_appointment(
    data: AppointmentCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "receptionist"))
):

    patient = db.query(Patient).filter(
        Patient.id == data.patient_id
    ).first()

    provider = db.query(Provider).filter(
        Provider.id == data.provider_id,
        Provider.is_available.is_(True)
    ).first()

    if not patient or not provider:
        raise HTTPException(
            404,
            "Patient or available provider not found"
        )

    if data.appointment_date.tzinfo is not None:
        appointment_time = data.appointment_date.astimezone(
            timezone.utc
        ).replace(tzinfo=None)
    else:
        appointment_time = data.appointment_date

    conflict = db.query(Appointment).filter(
        Appointment.provider_id == data.provider_id,
        Appointment.appointment_date == appointment_time,
        Appointment.status.in_(["scheduled", "confirmed"])
    ).first()

    if conflict:
        raise HTTPException(
            409,
            "Provider already has an appointment at this time"
        )

    appointment = Appointment(
        patient_id=data.patient_id,
        provider_id=data.provider_id,
        appointment_date=appointment_time,
        reason=data.reason
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return {
        "message": "Appointment booked",
        "appointment_id": str(appointment.id)
    }


@router.get("/")
def list_appointments(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(Appointment).order_by(
        Appointment.appointment_date.desc()
    ).all()


@router.patch("/{appointment_id}/status")
def update_appointment_status(
    appointment_id: uuid.UUID,
    status: str,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "receptionist"))
):

    if status not in [
        "scheduled", "confirmed", "completed", "cancelled"
    ]:
        raise HTTPException(400, "Invalid appointment status")

    appointment = db.query(Appointment).filter(
        Appointment.id == appointment_id
    ).first()

    if not appointment:
        raise HTTPException(404, "Appointment not found")

    appointment.status = status
    db.commit()

    return {"message": "Appointment status updated"}
