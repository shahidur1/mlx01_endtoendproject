from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="Placement Prediction API")

# Load the saved model
model = joblib.load("placement_model.joblib")

# Define expected input JSON structure
class StudentInput(BaseModel):
    cgpa: float
    iq: int

@app.post("/predict")
def predict_placement(student: StudentInput):
    # Match the exact column names used during training
    input_df = pd.DataFrame([[student.cgpa, student.iq]], columns=["cgpa", "iq"])
    
    # Predict class (0 or 1)
    prediction = model.predict(input_df)[0]
    
    # Convert 1/0 to Yes/No
    result_text = "Yes" if prediction == 1 else "No"
    
    return {
        "placement_code": int(prediction),
        "placement": result_text
    }
