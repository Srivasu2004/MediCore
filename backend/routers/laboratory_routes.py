
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import LaboratoryTest, Patient
from schemas import LaboratoryCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_lab_test(
    data: LaboratoryCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse"))
):

    patient = db.query(Patient).filter(
        Patient.id == data.patient_id
    ).first()

    if not patient:
        raise HTTPException(404, "Patient not found")

    test = LaboratoryTest(**data.model_dump())

    db.add(test)
    db.commit()
    db.refresh(test)

    return {
        "message": "Laboratory test created",
        "test_id": str(test.id)
    }


@router.get("/")
def list_lab_tests(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(LaboratoryTest).order_by(
        LaboratoryTest.created_at.desc()
    ).all()


@router.patch("/{test_id}/result")
def update_lab_result(
    test_id: str,
    result: str,
    status: str,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor", "nurse"))
):

    if status not in ["pending", "completed", "cancelled"]:
        raise HTTPException(400, "Invalid laboratory status")

    test = db.query(LaboratoryTest).filter(
        LaboratoryTest.id == test_id
    ).first()

    if not test:
        raise HTTPException(404, "Test not found")

    test.test_result = result
    test.status = status

    db.commit()

    return {"message": "Laboratory result updated"}
