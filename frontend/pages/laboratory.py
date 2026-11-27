
import streamlit as st
import pandas as pd

from api_client import api_get, api_post, api_patch


def show_laboratory():

    st.title("🧪 Laboratory Management")

    patients = api_get("/api/patients/")

    if not patients:
        st.info("Register a patient first.")
        return

    patient_map = {
        f"{p['first_name']} {p['last_name']}": p["id"]
        for p in patients
    }

    with st.form("lab_form"):

        patient = st.selectbox("Patient", list(patient_map))
        test_name = st.text_input("Test Name")

        submit = st.form_submit_button("Create Test")

    if submit:

        if not test_name.strip():
            st.error("Enter a test name.")
        else:
            result = api_post(
                "/api/laboratory/",
                {
                    "patient_id": patient_map[patient],
                    "test_name": test_name
                }
            )

            st.success(result["message"])

    st.subheader("Laboratory Records")

    records = api_get("/api/laboratory/")

    if records:
        st.dataframe(
            pd.DataFrame(records),
            use_container_width=True
        )

        test_map = {
            f"{item['test_name']} - {item['id']}": item["id"]
            for item in records
        }

        selected = st.selectbox(
            "Select Test to Update",
            list(test_map)
        )

        result_value = st.text_input("Test Result")

        status = st.selectbox(
            "Status",
            ["pending", "completed", "cancelled"]
        )

        if st.button("Update Laboratory Result"):
            response = api_patch(
                f"/api/laboratory/{test_map[selected]}/result",
                params={
                    "result": result_value,
                    "status": status
                }
            )

            st.success(response["message"])
            st.rerun()
