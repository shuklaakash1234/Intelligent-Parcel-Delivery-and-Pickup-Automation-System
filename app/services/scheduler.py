import datetime as dt
from app.models.parcel import PickupPredictionRequest, PickupPredictionResponse

def predict_pickup_window(req: PickupPredictionRequest) -> PickupPredictionResponse:
    # stub model: window = next hour +/- 15 minutes
    base = req.reference_time or dt.datetime.utcnow()
    start = base + dt.timedelta(minutes=30)
    end = start + dt.timedelta(minutes=45)
    return PickupPredictionResponse(
        location=req.location,
        start_window=start,
        end_window=end,
        confidence=0.82,
        predicted_load=min( max(int(req.historical_avg * 1.1), 1), req.capacity ),
    )
