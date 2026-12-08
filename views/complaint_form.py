import streamlit as st
from utils.helpers import clean_text
from services.complaint_service import validate_complaint


def show_complaint_form():

    if "complaints" not in st.session_state:
        st.session_state.complaints = []

    st.header("Report a Civic Issue")

    st.write("Provide details about the issue in your community.")

    with st.form("complaint_form"):

        title = st.text_input("Complaint Title")

        description = st.text_area("Complaint Description")

        location = st.text_input("Location")

        image = st.file_uploader(
            "Upload Supporting Image (Optional)",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button("Submit Complaint")

    if submitted:

        cleaned_title = clean_text(title)
        cleaned_description = clean_text(description)
        cleaned_location = clean_text(location)

        errors = validate_complaint(
            cleaned_title,
            cleaned_description,
            cleaned_location
        )

        if errors:
            for error in errors:
                st.error(error)

        else:
            complaint = {
                "title": title,
                "description": description,
                "location": location,
                "image_name": image.name if image is not None else None,
                "status": "Pending"
            }

            st.session_state.complaints.append(complaint)

            st.success("Complaint submitted successfully!")

    st.divider()

    st.subheader("Submitted Complaints")

    st.write(
        "Total Complaints:",
        len(st.session_state.complaints)
    )

    st.write(st.session_state.complaints)