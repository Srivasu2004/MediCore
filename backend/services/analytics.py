
from sqlalchemy.orm import Session
from sqlalchemy import func

from models import (
    Patient,
    Provider,
    Appointment,
    Invoice
)


def get_dashboard_statistics(db: Session):

    total_patients = db.query(
        func.count(Patient.id)
    ).scalar() or 0

    total_providers = db.query(
        func.count(Provider.id)
    ).scalar() or 0

    total_appointments = db.query(
        func.count(Appointment.id)
    ).scalar() or 0

    pending_appointments = db.query(
        func.count(Appointment.id)
    ).filter(
        Appointment.status == "scheduled"
    ).scalar() or 0

    revenue = db.query(
        func.coalesce(func.sum(Invoice.amount), 0)
    ).filter(
        Invoice.status == "paid"
    ).scalar()

    return {
        "total_patients": total_patients,
        "total_providers": total_providers,
        "total_appointments": total_appointments,
        "pending_appointments": pending_appointments,
        "total_revenue": float(revenue)
    }
