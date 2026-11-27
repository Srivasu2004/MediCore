
import streamlit as st
import requests
import os

from dotenv import load_dotenv
from api_client import api_get

# Load environment variables
load_dotenv()

API_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

# Streamlit configuration
st.set_page_config(
    page_title="MediCore",
    page_icon="🏥",
    layout="wide"
)

# Initialize session state
if "token" not in st.session_state:
    st.session_state.token = None

if "user" not in st.session_state:
    st.session_state.user = None


# ==============================
# LOGIN FUNCTION
# ==============================

def login():

    st.title("🏥 MediCore")
    st.subheader("Healthcare Management System")

    # Login / Registration selection
    auth_option = st.radio(
        "Choose an option",
        ["Login", "Join as New Patient"],
        horizontal=True
    )

    # ==============================
    # EXISTING USER LOGIN
    # ==============================

    if auth_option == "Login":

        st.subheader("Welcome Back!")

        with st.form("login_form"):

            email = st.text_input("Email")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if submitted:

            if not email.strip() or not password:
                st.warning("Please enter email and password.")

            else:
                try:

                    response = requests.post(
                        f"{API_URL}/api/auth/login",
                        json={
                            "email": email.strip(),
                            "password": password
                        },
                        timeout=15
                    )

                    response.raise_for_status()

                    result = response.json()

                    st.session_state.token = result["access_token"]

                    st.success("Login successful!")

                    st.rerun()

                except requests.exceptions.HTTPError:

                    st.error(
                        f"Login failed: HTTP {response.status_code}"
                    )

                    st.error(response.text)

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to MediCore backend."
                    )

                except requests.exceptions.Timeout:

                    st.error("Request timed out.")

                except Exception as e:

                    st.error(f"Unexpected error: {e}")

    # ==============================
    # NEW PATIENT REGISTRATION
    # ==============================

    elif auth_option == "Join as New Patient":

        st.subheader("Create Your MediCore Account")

        st.write(
            "Register as a new patient to access MediCore."
        )

        with st.form("registration_form"):

            full_name = st.text_input(
                "Full Name"
            )

            email = st.text_input(
                "Email Address"
            )

            password = st.text_input(
                "Create Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            register_submitted = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

        if register_submitted:

            if not full_name.strip():
                st.warning("Please enter your full name.")

            elif not email.strip():
                st.warning("Please enter your email address.")

            elif not password:
                st.warning("Please create a password.")

            elif len(password) < 8:
                st.warning(
                    "Password must contain at least 8 characters."
                )

            elif password != confirm_password:
                st.error("Passwords do not match.")

            else:

                try:

                    response = requests.post(
                        f"{API_URL}/api/auth/register",
                        json={
                            "full_name": full_name.strip(),
                            "email": email.strip(),
                            "password": password,
                            "role": "patient"
                        },
                        timeout=15
                    )

                    response.raise_for_status()

                    result = response.json()

                    st.success(
                        "Registration successful!"
                    )

                    st.info(
                        "Your account has been created. "
                        "Select Login above and use your registered credentials."
                    )

                except requests.exceptions.HTTPError:

                    try:
                        error_data = response.json()
                        error_message = error_data.get(
                            "detail",
                            response.text
                        )
                    except ValueError:
                        error_message = response.text

                    st.error(
                        f"Registration failed: HTTP "
                        f"{response.status_code}"
                    )

                    st.error(error_message)

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to MediCore backend."
                    )

                except requests.exceptions.Timeout:

                    st.error("Registration request timed out.")

                except Exception as e:

                    st.error(
                        f"Unexpected error: {e}"
                    )


# ==============================
# DASHBOARD FUNCTION
# ==============================

def dashboard():

    st.sidebar.title("🏥 MediCore")

    menu = st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "Patients",
            "Providers",
            "Appointments",
            "Encounters",
            "Laboratory",
            "Billing",
            "Consent",
            "Logout"
        ]
    )

    # Dashboard
    if menu == "Dashboard":

        st.title("Healthcare Dashboard")

        try:

            patients = api_get("/api/patients/")
            appointments = api_get("/api/appointments/")
            providers = api_get("/api/providers/")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Total Patients",
                len(patients)
            )

            c2.metric(
                "Appointments",
                len(appointments)
            )

            c3.metric(
                "Providers",
                len(providers)
            )

            st.subheader("Recent Patients")

            if patients:
                st.dataframe(
                    patients,
                    use_container_width=True
                )
            else:
                st.info(
                    "No patients registered yet."
                )

        except Exception as e:

            st.error(
                f"Dashboard loading failed: {e}"
            )

    # Patients
    elif menu == "Patients":

        from pages.patients import show_patients

        show_patients()

    # Providers
    elif menu == "Providers":

        from pages.providers import show_providers

        show_providers()

    # Appointments
    elif menu == "Appointments":

        from pages.appointments import show_appointments

        show_appointments()

    # Encounters
    elif menu == "Encounters":

        from pages.encounters import show_encounters

        show_encounters()

    # Laboratory
    elif menu == "Laboratory":

        from pages.laboratory import show_laboratory

        show_laboratory()

    # Billing
    elif menu == "Billing":

        from pages.billing import show_billing

        show_billing()

    # Consent
    elif menu == "Consent":

        from pages.consent import show_consent

        show_consent()

    # Logout
    elif menu == "Logout":

        st.session_state.clear()

        st.rerun()


# ==============================
# APPLICATION ENTRY POINT
# ==============================

if st.session_state.token is None:

    login()

else:

    dashboard()
