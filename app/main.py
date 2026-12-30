from app.ml_pipeline.predictor_model import PhishingPredictor
import re
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, field_validator
from app.core.config import XGB_MODEL_PATH, BERT_MODEL_PATH
from app.core.models import EmailRequest



app = FastAPI(title="Phishing Detection API")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Only allow the domains in the list above
    allow_credentials=True,
    allow_methods=["*"],          # Allows all HTTP methods (POST, GET, etc.)
    allow_headers=["*"],          # Allows all headers (Content-Type, etc.)
)


# Load models once
predictor = PhishingPredictor(BERT_MODEL_PATH, XGB_MODEL_PATH)


@app.get("/")
def read_root():
    return {"message": "Phishing Detection API is running."}


@app.post("/predict")
def get_prediction(email: EmailRequest):
    """
    Predict whether an email is phishing or legitimate.
    """
    try:
        return predictor.predict(email.subject,email.body)
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))





# Run Server

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8500)