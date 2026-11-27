
import os
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application configuration
APP_NAME = "MediCore"
APP_ICON = "🏥"

# Backend configuration
API_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000"
).rstrip("/")

# API endpoints
AUTH_LOGIN = f"{API_URL}/api/auth/login"

# Session initialization
def initialize_session():

    if "token" not in st.session_state:
        st.session_state.token = None

    if "user" not in st.session_state:
        st.session_state.user = None


# Authentication status
def is_authenticated():
    return bool(st.session_state.get("token"))


# Logout
def logout():
    st.session_state.token = None
    st.session_state.user = None
    st.rerun()
