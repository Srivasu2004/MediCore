
import streamlit as st
import pandas as pd

from api_client import api_get, api_post, api_patch


def show_billing():

    st.title("💳 Billing Management")

    patients = api_get("/api/patients/")

    if not patients:
        st.info("Register a patient first.")
        return

    patient_map = {
        f"{p['first_name']} {p['last_name']}": p["id"]
        for p in patients
    }

    with st.form("invoice_form"):

        patient = st.selectbox("Patient", list(patient_map))
        invoice_number = st.text_input("Invoice Number")
        amount = st.number_input(
            "Amount",
            min_value=0.01,
            step=100.0
        )

        submit = st.form_submit_button("Generate Invoice")

    if submit:

        result = api_post(
            "/api/billing/",
            {
                "patient_id": patient_map[patient],
                "invoice_number": invoice_number,
                "amount": amount
            }
        )

        st.success(result["message"])

    st.subheader("Invoices")

    invoices = api_get("/api/billing/")

    if invoices:
        st.dataframe(
            pd.DataFrame(invoices),
            use_container_width=True
        )

        unpaid = [
            invoice for invoice in invoices
            if invoice["status"] == "unpaid"
        ]

        if unpaid:
            invoice_map = {
                invoice["invoice_number"]: invoice["id"]
                for invoice in unpaid
            }

            selected = st.selectbox(
                "Select Unpaid Invoice",
                list(invoice_map)
            )

            if st.button("Mark as Paid"):
                result = api_patch(
                    f"/api/billing/{invoice_map[selected]}/pay"
                )

                st.success(result["message"])
                st.rerun()
