from fastapi import FastAPI, HTTPException

from app.schemas.house_schema import HouseDetails
from app.services.prediction_service import (
    get_house_price,
    get_model_details
)

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Housing Price Prediction API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def check_health():
    """Checks if service is running."""

    return {
        "status": "UP"
    }


@app.get("/model-info")
def model_info():
    """Returns model details and coefficients."""

    try:
        return get_model_details()

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to fetch model details: {str(error)}"
        )


@app.post("/predict")
def predict_house_price(house_details: HouseDetails):
    """Predicts price for given house details."""

    try:

        price = get_house_price(house_details)

        return {
            "predicted_price": price
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )