import streamlit as st
import requests

st.set_page_config(
    page_title="E-commerce Analytics",
    page_icon="🛒",
    layout="wide"
)

st.title("E-commerce Sales Analytics Dashboard")

st.write(
    "Explore sales trends and product performance "
    "through interactive visualizations."
)

try:
    response = requests.get(
        "http://127.0.0.1:8000/health",
        timeout=5
    )
    response.raise_for_status()
    st.success("API connected successfully.")
except requests.RequestException:
    st.error("API is unavailable. Please start the FastAPI server.")
