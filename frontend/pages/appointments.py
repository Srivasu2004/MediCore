
import streamlit as st
import pandas as pd

from api_client import api_get, api_post


def show_appointments():

    st.title("📅 Appointment Management")

    try:
        patients = api_get("/api/patients/")
        providers = api_get("/api/providers/")

        if not patients or not providers:
            st.warning("Register patients and providers first.")
            return

        with st.form("appointment_form"):

            patient_options = {
                f"{p['first_name']} {p['last_name']} ({p['patient_number']})": p["id"]
                for p in patients
            }

            provider_options = {
                f"{p['specialization']} - {p['id']}": p["id"]
                for p in providers if p["is_available"]
            }

            if not provider_options:
                st.warning("No available providers.")
                return

            patient = st.selectbox(
                "Patient",
                list(patient_options)
            )

            provider = st.selectbox(
                "Provider",
                list(provider_options)
            )

            date = st.date_input("Appointment Date")
            time = st.time_input("Appointment Time")
            reason = st.text_area("Reason")

            submit = st.form_submit_button("Book Appointment")

        if submit:

            appointment_datetime = (
                f"{date}T{time.isoformat()}"
            )

            result = api_post(
                "/api/appointments/",
                {
                    "patient_id": patient_options[patient],
                    "provider_id": provider_options[provider],
                    "appointment_date": appointment_datetime,
                    "reason": reason
                }
            )

            st.success(result["message"])

        st.subheader("Appointment Schedule")

        appointments = api_get("/api/appointments/")

        if appointments:
            st.dataframe(
                pd.DataFrame(appointments),
                use_container_width=True
            )

    except Exception as error:
        st.error(str(error))
