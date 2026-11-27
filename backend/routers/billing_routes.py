
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Invoice, Patient
from schemas import InvoiceCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_invoice(
    data: InvoiceCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "receptionist"))
):

    patient = db.query(Patient).filter(
        Patient.id == data.patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    existing = db.query(Invoice).filter(
        Invoice.invoice_number == data.invoice_number
    ).first()

    if existing:
        raise HTTPException(409, "Invoice number already exists")

    invoice = Invoice(**data.model_dump())

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    return {
        "message": "Invoice generated",
        "invoice_id": str(invoice.id)
    }


@router.get("/")
def list_invoices(
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "receptionist"))
):

    return db.query(Invoice).all()


@router.patch("/{invoice_id}/pay")
def mark_invoice_paid(
    invoice_id: str,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "receptionist"))
):

    invoice = db.query(Invoice).filter(
        Invoice.id == invoice_id
    ).first()

    if not invoice:
        raise HTTPException(404, "Invoice not found")

    if invoice.status != "unpaid":
        raise HTTPException(409, "Invoice is not unpaid")

    invoice.status = "paid"
    db.commit()

    return {"message": "Invoice marked as paid"}
