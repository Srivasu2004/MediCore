
import streamlit as st
import pandas as pd

from api_client import api_get


def show_providers():

    st.title("👨‍⚕️ Healthcare Providers")

    try:
        providers = api_get("/api/providers/")

        if providers:
            st.dataframe(
                pd.DataFrame(providers),
                use_container_width=True
            )
        else:
            st.info("No providers available.")

    except Exception as error:
        st.error(str(error))
