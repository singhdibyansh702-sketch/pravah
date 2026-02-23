"""FastAPI app for serving Navi Mumbai house price predictions."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .model import load_model, predict
from .schemas import PredictRequest, PredictResponse


app = FastAPI(title="NaviMumbai House Price Predictor", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    """Load model into global state at startup."""
    global PIPELINE
    PIPELINE = load_model()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict_endpoint(req: PredictRequest):
    try:
        price = predict(PIPELINE, req.features)
        return PredictResponse(price=price)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
