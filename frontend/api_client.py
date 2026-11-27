
import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000"
)


def get_headers():
    token = st.session_state.get("token")

    headers = {
        "Content-Type": "application/json"
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    return headers


def api_get(endpoint, params=None):
    response = requests.get(
        f"{BASE_URL}{endpoint}",
        headers=get_headers(),
        params=params,
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def api_post(endpoint, data):
    response = requests.post(
        f"{BASE_URL}{endpoint}",
        json=data,
        headers=get_headers(),
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def api_put(endpoint, data):
    response = requests.put(
        f"{BASE_URL}{endpoint}",
        json=data,
        headers=get_headers(),
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def api_patch(endpoint, params=None, data=None):
    response = requests.patch(
        f"{BASE_URL}{endpoint}",
        params=params,
        json=data,
        headers=get_headers(),
        timeout=15
    )
    response.raise_for_status()
    return response.json()
