
import streamlit as st
import pandas as pd

from api_client import api_get, api_post


def show_patients():

    st.title("👥 Patient Management")

    with st.expander("Register New Patient"):

        with st.form("patient_form"):

            first_name = st.text_input("First Name")
            last_name = st.text_input("Last Name")
            dob = st.date_input("Date of Birth")
            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other", "Prefer not to say"]
            )
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            address = st.text_area("Address")
            blood_group = st.selectbox(
                "Blood Group",
                ["Unknown", "A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
            )

            submitted = st.form_submit_button("Register Patient")

        if submitted:

            if not first_name.strip() or not last_name.strip():
                st.error("First and last name are required.")
            else:
                try:
                    result = api_post(
                        "/api/patients/",
                        {
                            "first_name": first_name,
                            "last_name": last_name,
                            "date_of_birth": str(dob),
                            "gender": gender,
                            "phone": phone or None,
                            "email": email or None,
                            "address": address or None,
                            "blood_group": blood_group
                        }
                    )

                    st.success(result["message"])
                    st.rerun()

                except Exception as error:
                    st.error(str(error))

    st.subheader("Patient Directory")

    search = st.text_input("Search Patient")

    try:
        patients = api_get(
            "/api/patients/",
            params={"search": search}
        )

        if patients:
            df = pd.DataFrame(patients)

            display_columns = [
                c for c in [
                    "patient_number",
                    "first_name",
                    "last_name",
                    "phone",
                    "email",
                    "gender"
                ] if c in df.columns
            ]

            st.dataframe(
                df[display_columns],
                use_container_width=True
            )
        else:
            st.info("No patients found.")

    except Exception as error:
        st.error(str(error))
