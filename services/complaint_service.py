from utils.helpers import clean_text


def validate_complaint(title, description, location):
    errors = []

    if not clean_text(title):
        errors.append("Complaint title is required.")

    if not clean_text(description):
        errors.append("Complaint description is required.")

    if not clean_text(location):
        errors.append("Location is required.")

    return errors