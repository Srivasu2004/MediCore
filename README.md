
# 🏥 MediCore – Healthcare Management System

## 1. Project Overview

MediCore is a full-stack Healthcare Management System designed to simplify and manage healthcare operations digitally.

The application provides a centralized platform for managing patients, healthcare providers, appointments, medical encounters, laboratory tests, billing, patient consent, and healthcare reports.

MediCore aims to improve healthcare administration, reduce manual paperwork, organize patient information, and support efficient communication between healthcare staff and patients.

**Project Type:** Full-Stack Web Application  
**Domain:** Healthcare / HealthTech  
**Frontend:** Python – Streamlit  
**Backend:** Python – FastAPI  
**Database:** PostgreSQL  
**ORM:** SQLAlchemy  
**Authentication:** JWT Authentication  
**Validation:** Pydantic  
**Testing:** Pytest  
**Development Tool:** Visual Studio Code  
**Version Control:** Git and GitHub  

---

## 2. Project Objectives

- Develop a centralized healthcare management platform.
- Maintain patient registration and medical information.
- Manage doctors and healthcare providers.
- Schedule and track appointments.
- Record patient encounters and diagnoses.
- Manage laboratory test information.
- Generate and manage billing records.
- Maintain patient consent information.
- Provide healthcare analytics and reports.
- Implement secure authentication and role-based access control.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend development |
| FastAPI | Backend REST API |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| JWT | User authentication |
| Passlib | Password hashing |
| Requests | API communication |
| Pandas | Data analysis |
| Plotly | Interactive charts |
| Pytest | Backend testing |
| Git | Version control |
| GitHub | Source code management |

---

## 4. Project Architecture

MediCore follows a frontend-backend-database architecture.

```text
                 MediCore
                    |
          ---------------------
          |                   |
       Frontend            Backend
       Streamlit           FastAPI
          |                   |
          |              REST APIs
          |                   |
          ---------------------
                    |
                 Database
                PostgreSQL
```

### Frontend

The Streamlit frontend provides an interactive interface for users to access healthcare management modules.

### Backend

The FastAPI backend handles business logic, API requests, authentication, authorization, and database operations.

### Database

PostgreSQL stores patient records, provider information, appointments, encounters, laboratory records, invoices, and consent information.

---

## 5. Project Folder Structure

```text
MediCore/
│
├── frontend/
│   ├── app.py
│   ├── config.py
│   ├── api_client.py
│   ├── requirements.txt
│   │
│   └── pages/
│       ├── __init__.py
│       ├── dashboard.py
│       ├── patients.py
│       ├── providers.py
│       ├── appointments.py
│       ├── encounters.py
│       ├── laboratory.py
│       ├── billing.py
│       ├── consent.py
│       └── reports.py
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── requirements.txt
│   │
│   ├── routers/
│   │   ├── auth_routes.py
│   │   ├── patient_routes.py
│   │   ├── provider_routes.py
│   │   ├── appointment_routes.py
│   │   ├── encounter_routes.py
│   │   ├── laboratory_routes.py
│   │   ├── billing_routes.py
│   │   └── consent_routes.py
│   │
│   └── services/
│       └── analytics.py
│
├── database/
│   ├── schema.sql
│   └── seed.sql
│
├── tests/
│   └── test_api.py
│
├── .env.example
├── .gitignore
└── README.md
```

---

## 6. Main Modules

### 6.1 Dashboard

- Displays total patient count.
- Shows appointment statistics.
- Displays provider information.
- Provides a centralized overview of healthcare operations.

### 6.2 Patient Management

- Register new patients.
- View patient information.
- Maintain patient records.
- Update patient details.

### 6.3 Provider Management

- Maintain healthcare provider information.
- Manage doctor profiles.
- View available providers.

### 6.4 Appointment Management

- Schedule appointments.
- View appointment details.
- Track appointment status.
- Manage doctor and patient appointments.

### 6.5 Encounter Management

- Maintain patient visit records.
- Record clinical notes.
- Store diagnosis information.

### 6.6 Laboratory Management

- Maintain laboratory test records.
- Track test status.
- Store laboratory results.

### 6.7 Billing Management

- Generate patient invoices.
- Maintain billing information.
- Track payment status.

### 6.8 Consent Management

- Maintain patient consent records.
- Track consent status.
- Support patient authorization workflows.

### 6.9 Reports and Analytics

- Display patient statistics.
- Analyze appointment information.
- Generate provider reports.
- Display laboratory and billing summaries.
- Export available report data.

---

## 7. System Requirements

Before running MediCore, install:

- Python 3.12
- PostgreSQL
- Visual Studio Code
- Git
- Python pip package manager

---

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MediCore.git
```

Navigate into the project:

```bash
cd MediCore
```

### Step 2: Create Virtual Environment

```bash
py -3.12 -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Backend Requirements

```bash
pip install -r backend/requirements.txt
```

### Step 4: Install Frontend Requirements

```bash
pip install -r frontend/requirements.txt
```

### Step 5: Install Testing Requirements

```bash
pip install pytest httpx
```

---

## 9. PostgreSQL Database Configuration

Start PostgreSQL and create a database named:

```sql
CREATE DATABASE medicore;
```

Execute the database schema:

```powershell
psql -U postgres -d medicore -f database/schema.sql
```

If you use pgAdmin, open the Query Tool for the `medicore` database and execute the contents of `database/schema.sql`.

Execute the seed file if it contains the initial records:

```powershell
psql -U postgres -d medicore -f database/seed.sql
```

---

## 10. Environment Configuration

Create a `.env` file in the MediCore root directory.

Example:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/medicore

SECRET_KEY=REPLACE_WITH_A_LONG_RANDOM_SECRET

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30

BACKEND_URL=http://localhost:8000
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Generate a secure JWT secret instead of using the example value.

Do not upload `.env` to GitHub.

---

## 11. Running the Application

MediCore requires two terminals.

### Terminal 1: Start Backend

```powershell
cd backend
..\venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8000
```

Backend URL:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### Terminal 2: Start Frontend

```powershell
cd frontend
..\venv\Scripts\Activate.ps1
streamlit run app.py
```

Frontend URL:

http://localhost:8501

---

## 12. API Endpoints

The backend exposes REST API endpoints for the main healthcare modules.

| Module | Endpoint |
|---|---|
| Authentication | `/api/auth/login` |
| Patients | `/api/patients/` |
| Providers | `/api/providers/` |
| Appointments | `/api/appointments/` |
| Encounters | `/api/encounters/` |
| Laboratory | `/api/laboratory/` |
| Billing | `/api/billing/` |
| Consent | `/api/consent/` |

Use the FastAPI Swagger documentation to inspect available operations, request formats, and responses.

---

## 13. Authentication and Security

MediCore uses JWT-based authentication to protect API resources.

Security features include:

- User login authentication.
- Hashed password storage.
- JWT access tokens.
- Role-based access control.
- Protected API endpoints.
- Environment-based secret configuration.

Access permissions should be configured according to the user's assigned role.

---

## 14. Testing

MediCore uses Pytest and FastAPI TestClient for backend testing.

Run the tests from the project root:

```powershell
python -m pytest tests/test_api.py -v
```

The tests cover basic API availability, documentation, login behavior, and authentication protection.

---

## 15. Future Enhancements

- Electronic Health Records (EHR).
- Prescription management.
- Medication inventory.
- Insurance claim processing.
- Email and SMS notifications.
- Advanced appointment scheduling.
- Doctor availability management.
- Patient self-service portal.
- Advanced healthcare analytics.
- Docker-based deployment.
- Automated CI/CD pipeline.

---

## 16. Conclusion

MediCore demonstrates how modern Python technologies can be used to develop a centralized Healthcare Management System.

By combining Streamlit, FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication, the project provides a structured foundation for managing healthcare information and administrative operations.

The project also provides practical experience in full-stack development, REST API integration, database management, authentication, testing, and software development practices.

---

## 17. Disclaimer

MediCore is an educational software project and demonstration system.

It is not a certified clinical system and should not be used for real patient care without appropriate clinical validation, security controls, privacy safeguards, regulatory compliance, and professional review.

---

## Author

**Developed as a Healthcare Management System Project**

**Project Name:** MediCore  
**Domain:** Healthcare / HealthTech  
**Programming Language:** Python
