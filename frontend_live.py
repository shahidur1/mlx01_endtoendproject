import os
import streamlit as st
import requests

# Uses Render's live FastAPI URL in production, or localhost locally
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.title("Student Placement Predictor")
st.write("Enter a student's CGPA and IQ to check placement eligibility.")

cgpa = st.number_input("CGPA (0.0 - 10.0)", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
iq = st.number_input("IQ Score", min_value=50, max_value=200, value=110, step=1)

if st.button("Predict Placement"):
    payload = {"cgpa": cgpa, "iq": iq}
    try:
        response = requests.post(f"{API_URL}/predict", json=payload)
        if response.status_code == 200:
            placement = response.json()["placement"]
            if placement == "Yes":
                st.success(f"Placement Prediction: **{placement}** (Likely to be placed)")
            else:
                st.warning(f"Placement Prediction: **{placement}** (Not likely to be placed)")
        else:
            st.error("API returned an error. Check your FastAPI server.")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI backend.")
