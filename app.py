import pickle
from fastapi import FastAPI
from pydantic import BaseModel

# Load model
with open("pipeline_v1.bin", "rb") as f_in:
    pipeline = pickle.load(f_in)

app = FastAPI()

# Define input data model
class Lead(BaseModel):
    feature1: float
    feature2: float
    feature3: float
    # add all relevant features used in your pipeline

@app.post("/predict")
def predict(lead: Lead):
    # Convert input to list of dicts (or array) depending on your pipeline
    X = [lead.dict()]
    prediction = pipeline.predict_proba(X)[:, 1][0]  # lead score
    return {"lead_score": float(prediction)}
