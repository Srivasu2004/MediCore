
import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import api_get


def show_reports():

    st.title("📊 MediCore Reports & Analytics")

    st.caption(
        "Healthcare performance, patient activity, "
        "appointments and financial reports."
    )

    # --------------------------------
    # FETCH DATA
    # --------------------------------

    try:
        patients = api_get("/api/patients/")
        appointments = api_get("/api/appointments/")
        providers = api_get("/api/providers/")
        encounters = api_get("/api/encounters/")
        laboratory = api_get("/api/laboratory/")
        invoices = api_get("/api/billing/")

    except Exception as error:
        st.error(f"Unable to load reports: {error}")
        return

    # Convert API responses to DataFrames

    patient_df = pd.DataFrame(patients)
    appointment_df = pd.DataFrame(appointments)
    provider_df = pd.DataFrame(providers)
    encounter_df = pd.DataFrame(encounters)
    laboratory_df = pd.DataFrame(laboratory)
    invoice_df = pd.DataFrame(invoices)

    # --------------------------------
    # OVERVIEW STATISTICS
    # --------------------------------

    st.header("Healthcare Overview")

    total_patients = len(patient_df)
    total_appointments = len(appointment_df)
    total_providers = len(provider_df)
    total_encounters = len(encounter_df)
    total_lab_tests = len(laboratory_df)

    total_revenue = 0

    if not invoice_df.empty and "amount" in invoice_df.columns:
        paid_invoices = invoice_df[
            invoice_df["status"] == "paid"
        ]

        total_revenue = pd.to_numeric(
            paid_invoices["amount"],
            errors="coerce"
        ).fillna(0).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Patients", total_patients)
    col2.metric("Appointments", total_appointments)
    col3.metric("Providers", total_providers)

    col4, col5, col6 = st.columns(3)

    col4.metric("Encounters", total_encounters)
    col5.metric("Laboratory Tests", total_lab_tests)
    col6.metric("Revenue", f"₹{total_revenue:,.2f}")

    st.divider()

    # --------------------------------
    # REPORT TABS
    # --------------------------------

    tabs = st.tabs([
        "Patient Reports",
        "Appointment Reports",
        "Provider Reports",
        "Laboratory Reports",
        "Billing Reports"
    ])

    # --------------------------------
    # PATIENT REPORTS
    # --------------------------------

    with tabs[0]:

        st.subheader("Patient Statistics")

        if patient_df.empty:
            st.info("No patient records available.")

        else:

            if "gender" in patient_df.columns:

                gender_data = (
                    patient_df["gender"]
                    .fillna("Not specified")
                    .value_counts()
                    .reset_index()
                )

                gender_data.columns = [
                    "Gender",
                    "Count"
                ]

                fig = px.pie(
                    gender_data,
                    names="Gender",
                    values="Count",
                    title="Patient Gender Distribution"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.subheader("Patient Directory")

            st.dataframe(
                patient_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Patient Report",
                patient_df.to_csv(index=False).encode("utf-8"),
                file_name="medicore_patient_report.csv",
                mime="text/csv"
            )

    # --------------------------------
    # APPOINTMENT REPORTS
    # --------------------------------

    with tabs[1]:

        st.subheader("Appointment Analytics")

        if appointment_df.empty:
            st.info("No appointment records available.")

        else:

            if "status" in appointment_df.columns:

                status_data = (
                    appointment_df["status"]
                    .value_counts()
                    .reset_index()
                )

                status_data.columns = [
                    "Status",
                    "Count"
                ]

                fig = px.bar(
                    status_data,
                    x="Status",
                    y="Count",
                    title="Appointment Status Analysis",
                    text="Count"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            if "appointment_date" in appointment_df.columns:

                appointment_df["appointment_date"] = (
                    pd.to_datetime(
                        appointment_df["appointment_date"],
                        errors="coerce",
                        utc=True
                    )
                )

                appointment_df["Month"] = (
                    appointment_df["appointment_date"]
                    .dt.strftime("%Y-%m")
                )

                monthly_data = (
                    appointment_df
                    .dropna(subset=["Month"])
                    .groupby("Month")
                    .size()
                    .reset_index(name="Appointments")
                )

                if not monthly_data.empty:

                    fig = px.line(
                        monthly_data,
                        x="Month",
                        y="Appointments",
                        markers=True,
                        title="Monthly Appointment Trends"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            st.dataframe(
                appointment_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Appointment Report",
                appointment_df.to_csv(index=False).encode("utf-8"),
                file_name="medicore_appointment_report.csv",
                mime="text/csv"
            )

    # --------------------------------
    # PROVIDER REPORTS
    # --------------------------------

    with tabs[2]:

        st.subheader("Provider Statistics")

        if provider_df.empty:
            st.info("No provider records available.")

        else:

            if "specialization" in provider_df.columns:

                specialization_data = (
                    provider_df["specialization"]
                    .value_counts()
                    .reset_index()
                )

                specialization_data.columns = [
                    "Specialization",
                    "Providers"
                ]

                fig = px.bar(
                    specialization_data,
                    x="Specialization",
                    y="Providers",
                    title="Providers by Specialization",
                    text="Providers"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.dataframe(
                provider_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Provider Report",
                provider_df.to_csv(index=False).encode("utf-8"),
                file_name="medicore_provider_report.csv",
                mime="text/csv"
            )

    # --------------------------------
    # LABORATORY REPORTS
    # --------------------------------

    with tabs[3]:

        st.subheader("Laboratory Analytics")

        if laboratory_df.empty:
            st.info("No laboratory records available.")

        else:

            if "status" in laboratory_df.columns:

                lab_status = (
                    laboratory_df["status"]
                    .value_counts()
                    .reset_index()
                )

                lab_status.columns = [
                    "Status",
                    "Count"
                ]

                fig = px.pie(
                    lab_status,
                    names="Status",
                    values="Count",
                    title="Laboratory Test Status"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.dataframe(
                laboratory_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Laboratory Report",
                laboratory_df.to_csv(index=False).encode("utf-8"),
                file_name="medicore_laboratory_report.csv",
                mime="text/csv"
            )

    # --------------------------------
    # BILLING REPORTS
    # --------------------------------

    with tabs[4]:

        st.subheader("Financial Analytics")

        if invoice_df.empty:
            st.info("No invoice records available.")

        else:

            invoice_df["amount"] = pd.to_numeric(
                invoice_df["amount"],
                errors="coerce"
            ).fillna(0)

            paid_amount = invoice_df.loc[
                invoice_df["status"] == "paid",
                "amount"
            ].sum()

            unpaid_amount = invoice_df.loc[
                invoice_df["status"] == "unpaid",
                "amount"
            ].sum()

            col1, col2 = st.columns(2)

            col1.metric(
                "Paid Amount",
                f"₹{paid_amount:,.2f}"
            )

            col2.metric(
                "Outstanding Amount",
                f"₹{unpaid_amount:,.2f}"
            )

            status_data = (
                invoice_df.groupby("status")["amount"]
                .sum()
                .reset_index()
            )

            fig = px.bar(
                status_data,
                x="status",
                y="amount",
                title="Invoice Amount by Status",
                text="amount"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                invoice_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Billing Report",
                invoice_df.to_csv(index=False).encode("utf-8"),
                file_name="medicore_billing_report.csv",
                mime="text/csv"
            )

    # --------------------------------
    # FOOTER
    # --------------------------------

    st.divider()

    st.caption(
        "MediCore Healthcare Management System | "
        "Reports & Analytics Module"
    )

    st.caption(
        "Reports are generated from the currently "
        "available authorized API records."
    )
