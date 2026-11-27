
import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Add backend directory to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = PROJECT_ROOT / "backend"

sys.path.insert(0, str(BACKEND_DIR))

# Import FastAPI application
from backend.main import app

client = TestClient(app)


# -------------------------------------------------
# 1. Health Check
# -------------------------------------------------

def test_health_check():
    response = client.get("/")

    assert response.status_code == 200


# -------------------------------------------------
# 2. API Documentation
# -------------------------------------------------

def test_api_documentation():
    response = client.get("/docs")

    assert response.status_code == 200


# -------------------------------------------------
# 3. OpenAPI Schema
# -------------------------------------------------

def test_openapi_schema():
    response = client.get("/openapi.json")

    assert response.status_code == 200

    data = response.json()

    assert "paths" in data
    assert "info" in data


# -------------------------------------------------
# 4. Login Endpoint
# -------------------------------------------------

def test_login_endpoint_exists():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "invalid@example.com",
            "password": "wrongpassword"
        }
    )

    # Invalid credentials should not produce success
    assert response.status_code in [400, 401, 422]


# -------------------------------------------------
# 5. Patient Authentication
# -------------------------------------------------

def test_patients_require_authentication():
    response = client.get("/api/patients/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 6. Provider Authentication
# -------------------------------------------------

def test_providers_require_authentication():
    response = client.get("/api/providers/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 7. Appointment Authentication
# -------------------------------------------------

def test_appointments_require_authentication():
    response = client.get("/api/appointments/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 8. Encounter Authentication
# -------------------------------------------------

def test_encounters_require_authentication():
    response = client.get("/api/encounters/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 9. Laboratory Authentication
# -------------------------------------------------

def test_laboratory_requires_authentication():
    response = client.get("/api/laboratory/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 10. Billing Authentication
# -------------------------------------------------

def test_billing_requires_authentication():
    response = client.get("/api/billing/")

    assert response.status_code in [401, 403]


# -------------------------------------------------
# 11. Consent Authentication
# -------------------------------------------------

def test_consent_requires_authentication():
    response = client.get("/api/consent/")

    assert response.status_code in [401, 403]
