"""Model loader and prediction helpers."""
from pathlib import Path
from joblib import load
from typing import Any, Dict


MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "model.pkl"


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}. Run training first.")
    pipeline = load(MODEL_PATH)
    return pipeline


def predict(pipeline: Any, features: Dict[str, Any]) -> float:
    # pipeline expects a 2D array / DataFrame; build a single-row DataFrame
    import pandas as pd

    df = pd.DataFrame([features])
    preds = pipeline.predict(df)
    return float(preds[0])
