
from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = "patient"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact: Optional[str] = None


class PatientResponse(PatientCreate):
    id: str
    patient_number: str

    model_config = ConfigDict(from_attributes=True)


class ProviderCreate(BaseModel):
    user_id: str
    specialization: str
    license_number: str
    consultation_fee: Decimal = Field(ge=0)


class AppointmentCreate(BaseModel):
    patient_id: str
    provider_id: str
    appointment_date: datetime
    reason: Optional[str] = None


class EncounterCreate(BaseModel):
    patient_id: str
    provider_id: str
    appointment_id: Optional[str] = None
    chief_complaint: Optional[str] = None
    clinical_notes: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment_plan: Optional[str] = None


class LaboratoryCreate(BaseModel):
    patient_id: str
    encounter_id: Optional[str] = None
    test_name: str
    test_result: Optional[str] = None
    result_unit: Optional[str] = None
    reference_range: Optional[str] = None


class InvoiceCreate(BaseModel):
    patient_id: str
    invoice_number: str
    amount: Decimal = Field(gt=0)


class ConsentCreate(BaseModel):
    patient_id: str
    consent_type: str
    is_granted: bool
