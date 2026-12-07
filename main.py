<<<<<<< HEAD
=======

>>>>>>> f5c03d2bc08d00039a18ff227e10aea74c09f22b
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import joblib

class ApiInput(BaseModel):
    features: List[float]

class ApiOutput(BaseModel):
    forecast: float

app = FastAPI()
model = joblib.load("model.joblib")

@app.post("/predict")
async def predict(data: ApiInput) -> ApiOutput:
    prediction = model.predict([data.features])[0]
    return ApiOutput(forecast=float(prediction))
