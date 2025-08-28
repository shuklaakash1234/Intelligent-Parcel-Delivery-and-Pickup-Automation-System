from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from datetime import datetime

class RecognitionResult(BaseModel):
    barcode_data: str
    barcode_type: str
    confidence_score: float
    address_extracted: Dict[str, Any]
    processing_time_ms: int

class RouteAssignmentLite(BaseModel):
    driver_id: str
    route_id: str
    position_in_route: int
    estimated_delivery: Optional[str] = None
    priority_level: str
    optimization_score: float

class TrackingData(BaseModel):
    current_status: str
    location_history: List[Dict[str, Any]] = []
    predicted_eta: Optional[str] = None
    confidence_interval: Optional[int] = None

class AuditTrail(BaseModel):
    blockchain_hash: str
    chain_of_custody: List[str]
    anomalies_detected: List[str]
    compliance_status: str

class ParcelScanResult(BaseModel):
    parcel_id: str
    recognition_result: RecognitionResult
    route_assignment: Optional[RouteAssignmentLite] = None
    tracking_data: Optional[TrackingData] = None
    audit_trail: Optional[AuditTrail] = None
    performance_metrics: Dict[str, Any] = {}
    filename: Optional[str] = None

class ParcelCreateResponse(BaseModel):
    parcel_id: str
    saved: bool

class PickupPredictionRequest(BaseModel):
    location: Dict[str, float]  # {"lat": ..., "lng": ...}
    capacity: int = 10
    historical_avg: int = 5
    reference_time: Optional[datetime] = None

class PickupPredictionResponse(BaseModel):
    location: Dict[str, float]
    start_window: datetime
    end_window: datetime
    confidence: float
    predicted_load: int
