from fastapi import FastAPI
import pandas as pd
import joblib

model = joblib.load("house_price_pipeline.pkl")

app = FastAPI(title="California Housing Price Prediction API")

@app.get("/")
def home():
    return {"message": "California House Price Prediction API is running"}

@app.post("/predict")
def predict(features: dict):
    """
    Example input:
    {
      "MedInc": 3.5,
      "HouseAge": 25,
      "AveRooms": 4.5,
      "AveBedrms": 1.0,
      "Population": 500,
      "AveOccup": 3.0,
      "Latitude": 34.5,
      "Longitude": -118.2
    }
    """
    df = pd.DataFrame([features])

    prediction = model.predict(df)[0]

    return {"prediction": float(prediction)}
