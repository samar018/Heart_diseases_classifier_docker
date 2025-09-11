from fastapi import FastAPI
from joblib import load
from pathlib import Path
from app.schemas.HeartInput import HeartInput, predictionOutput
import numpy as np
import os

app = FastAPI()

# Load model
MODEL_PATH = Path("model/heart_model.joblib")
model = None
if MODEL_PATH.exists():
    model = load(MODEL_PATH)

# -------------------------------
# Health check
# -------------------------------
@app.get("/health")
def health():
    return {"status": "API is running"}

# -------------------------------
# Model info
# -------------------------------
@app.get("/info")
def info():
    return {
        "model_name": "Heart Disease Prediction Model",
        "model_type": str(type(model)),
        "input_features": [
            "age","sex","cp","trestbps","chol","fbs",
            "restecg","thalach","exang","oldpeak","slope","ca","thal"
        ],
        "output": "0 = No heart disease, 1 = Heart disease"
    }

# -------------------------------
# Predict endpoint
# -------------------------------
@app.post("/predict", response_model=predictionOutput)
def predict(input: HeartInput):
    if model is None:
        return {"prediction": -1}  # model not loaded

    data = np.array([[input.age, input.sex, input.cp, input.trestbps,
                      input.chol, input.fbs, input.restecg, input.thalach,
                      input.exang, input.oldpeak, input.slope, input.ca, input.thal]])
    prediction = model.predict(data)
    return {"prediction": int(prediction[0])}
