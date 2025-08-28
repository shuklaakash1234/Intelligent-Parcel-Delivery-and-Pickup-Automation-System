from fastapi import APIRouter
from app.models.parcel import PickupPredictionRequest, PickupPredictionResponse
from app.services.scheduler import predict_pickup_window

router = APIRouter()

@router.post("/pickup/predict", response_model=PickupPredictionResponse)
def predict_pickup(req: PickupPredictionRequest):
    return predict_pickup_window(req)
