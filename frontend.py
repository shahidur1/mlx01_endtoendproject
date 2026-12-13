import streamlit as st
import requests

st.title("Student Placement Predictor")
st.write("Enter a student's CGPA and IQ to check placement eligibility.")

# Two input variables
cgpa = st.number_input("CGPA (0.0 - 10.0)", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
iq = st.number_input("IQ Score", min_value=50, max_value=200, value=110, step=1)

# Prediction button
if st.button("Predict Placement"):
    payload = {
        "cgpa": cgpa,
        "iq": iq
    }
    
    try:
        #response = requests.post("http://127.0.0", json=payload)
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        #response = requests.post("http://localhost:8000/predict", json=payload)  #response is slow

        
        if response.status_code == 200:
            data = response.json()
            placement = data["placement"]
            
            # Display output text
            if placement == "Yes":
                st.success(f"Placement Prediction: **{placement}** (Likely to be placed)")
            else:
                st.warning(f"Placement Prediction: **{placement}** (Not likely to be placed)")
        else:
            st.error("API returned an error. Check your FastAPI server.")
            
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI. Make sure Uvicorn is running on port 8000.")
