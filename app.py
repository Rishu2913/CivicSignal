import streamlit as st
from views.complaint_form import show_complaint_form


st.set_page_config(
    page_title="CivicSignal",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ CivicSignal")
st.subheader("AI-Powered Public Complaint Intelligence System")

st.divider()

show_complaint_form()