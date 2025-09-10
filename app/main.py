from fastapi import FastAPI
from joblib import load
from pathlib import Path
from app.schemas.HeartInput import HeartInput
import numpy as np

app = FastAPI()

MODEL_PATH = Path("model/heart_model.joblib")
model = None
if MODEL_PATH.exists():
    model = load(MODEL_PATH)

@app.get("/")
def read_root():
    return {"message": "ML FastAPI app is running"}

@app.post("/predict")
def predict(input: HeartInput):
    if model is None:
        return {"error": "Model not loaded"}
    data = np.array([[input.age, input.sex, input.cp, input.trestbps, input.chol, input.fbs, input.restecg, input.thalach, input.exang, input.oldpeak, input.slope, input.ca, input.thal]])
    prediction = model.predict(data)
    return {"prediction": int(prediction[0])}
