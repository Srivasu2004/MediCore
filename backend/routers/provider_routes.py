
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Provider, User
from schemas import ProviderCreate
from auth import get_current_user, require_roles

router = APIRouter()


@router.post("/")
def create_provider(
    data: ProviderCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin"))
):

    account = db.query(User).filter(
        User.id == data.user_id,
        User.role == "doctor"
    ).first()

    if not account:
        raise HTTPException(
            404,
            "Doctor user account not found"
        )

    provider = Provider(**data.model_dump())

    db.add(provider)
    db.commit()
    db.refresh(provider)

    return {
        "message": "Provider created",
        "provider_id": str(provider.id)
    }


@router.get("/")
def list_providers(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(Provider).all()


@router.get("/{provider_id}")
def get_provider(
    provider_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    provider = db.query(Provider).filter(
        Provider.id == provider_id
    ).first()

    if not provider:
        raise HTTPException(404, "Provider not found")

    return provider


@router.patch("/{provider_id}/availability")
def update_availability(
    provider_id: str,
    available: bool,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "doctor"))
):

    provider = db.query(Provider).filter(
        Provider.id == provider_id
    ).first()

    if not provider:
        raise HTTPException(404, "Provider not found")

    provider.is_available = available
    db.commit()

    return {"message": "Availability updated"}
