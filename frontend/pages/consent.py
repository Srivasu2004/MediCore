
import streamlit as st
import pandas as pd

from api_client import api_get, api_post


def show_consent():

    st.title("📋 Patient Consent Management")

    patients = api_get("/api/patients/")

    if not patients:
        st.info("Register a patient first.")
        return

    patient_map = {
        f"{p['first_name']} {p['last_name']}": p["id"]
        for p in patients
    }

    with st.form("consent_form"):

        patient = st.selectbox("Patient", list(patient_map))

        consent_type = st.selectbox(
            "Consent Type",
            [
                "Treatment Consent",
                "Data Processing Consent",
                "Laboratory Consent",
                "Surgery Consent",
                "Information Sharing Consent"
            ]
        )

        granted = st.checkbox(
            "Consent granted by patient"
        )

        submit = st.form_submit_button("Save Consent")

    if submit:

        result = api_post(
            "/api/consents/",
            {
                "patient_id": patient_map[patient],
                "consent_type": consent_type,
                "is_granted": granted
            }
        )

        st.success(result["message"])

    records = api_get("/api/consents/")

    if records:
        st.subheader("Consent Records")

        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True
        )
