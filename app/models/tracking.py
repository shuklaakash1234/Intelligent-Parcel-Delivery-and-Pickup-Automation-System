from typing import Dict, Any
from pydantic import BaseModel

class TrackEvent(BaseModel):
    parcel_id: str
    timestamp: int
    location: Dict[str, float]  # {"lat":..., "lng":...}
    event: str  # e.g., "picked_up", "out_for_delivery", "delivered"

class TrackPushAck(BaseModel):
    ok: bool
