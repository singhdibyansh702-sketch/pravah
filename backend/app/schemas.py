from pydantic import BaseModel
from typing import Optional


class PredictRequest(BaseModel):
    """Input schema for prediction.

    Accepts arbitrary features as a dictionary of string keys to optional values.
    The backend will select features that were present at training time.
    """
    features: dict


class PredictResponse(BaseModel):
    price: float
