import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import XGB_MODEL_PATH, BERT_MODEL_PATH
from app.core.models import EmailRequest
from app.ml_pipeline.predictor_model import PhishingPredictor


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.predictor = PhishingPredictor(BERT_MODEL_PATH, XGB_MODEL_PATH)
    yield


app = FastAPI(title="Phishing Detection API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Only allow the domains in the list above
    allow_credentials=True,
    allow_methods=["*"],          # Allows all HTTP methods (POST, GET, etc.)
    allow_headers=["*"],          # Allows all headers (Content-Type, etc.)
)


@app.get("/")
def read_root():
    return {"message": "Phishing Detection API is running."}


@app.post("/predict")
def get_prediction(email: EmailRequest):
    try:
        return app.state.predictor.predict(email.subject, email.body)
    except Exception:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail="Prediction failed")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8500)