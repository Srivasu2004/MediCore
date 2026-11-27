
import streamlit as st
import pandas as pd

from api_client import api_get, api_post


def show_encounters():

    st.title("🩺 Clinical Encounters")

    patients = api_get("/api/patients/")
    providers = api_get("/api/providers/")

    if not patients or not providers:
        st.warning("Patients and providers are required.")
        return

    with st.form("encounter_form"):

        patient_map = {
            f"{p['first_name']} {p['last_name']}": p["id"]
            for p in patients
        }

        provider_map = {
            p["specialization"] + " - " + p["id"]: p["id"]
            for p in providers
        }

        patient = st.selectbox("Patient", list(patient_map))
        provider = st.selectbox("Doctor", list(provider_map))

        complaint = st.text_area("Chief Complaint")
        notes = st.text_area("Clinical Notes")
        diagnosis = st.text_area("Diagnosis")
        treatment = st.text_area("Treatment Plan")

        submit = st.form_submit_button("Save Encounter")

    if submit:

        result = api_post(
            "/api/encounters/",
            {
                "patient_id": patient_map[patient],
                "provider_id": provider_map[provider],
                "chief_complaint": complaint,
                "clinical_notes": notes,
                "diagnosis": diagnosis,
                "treatment_plan": treatment
            }
        )

        st.success(result["message"])

    st.subheader("Clinical Records")

    records = api_get("/api/encounters/")

    if records:
        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True
        )
