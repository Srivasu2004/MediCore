
import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import api_get


def show_dashboard():

    st.title("🏥 MediCore Dashboard")

    stats = api_get("/api/analytics/dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Patients", stats["total_patients"])
    c2.metric("Providers", stats["total_providers"])
    c3.metric("Appointments", stats["total_appointments"])
    c4.metric("Revenue", f"₹{stats['total_revenue']:,.2f}")

    st.divider()

    appointments = api_get("/api/appointments/")

    if appointments:

        df = pd.DataFrame(appointments)

        if "status" in df.columns:

            counts = (
                df["status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Count")
            )

            fig = px.pie(
                counts,
                names="Status",
                values="Count",
                title="Appointment Status"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.info(
        f"Pending appointments: {stats['pending_appointments']}"
    )
