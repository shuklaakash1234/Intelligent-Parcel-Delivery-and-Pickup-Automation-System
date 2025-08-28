from typing import Optional, List
from pydantic import BaseModel

class GeoPoint(BaseModel):
    lat: float
    lng: float

    @property
    def coordinates(self) -> list[float]:
        return [self.lat, self.lng]

class RouteStop(BaseModel):
    stop_id: str
    coordinates: list[float]  # [lat, lng]
    priority: Optional[str] = "standard"
    eta: Optional[str] = None

class RouteRequest(BaseModel):
    route_id: str
    driver_id: str
    start: GeoPoint
    stops: List[RouteStop]
    start_time: Optional[str] = None

class RouteAssignment(BaseModel):
    driver_id: str
    route_id: str
    position_in_route: int
    estimated_delivery: Optional[str]
    priority_level: str
    optimization_score: float
    stop: RouteStop

class RoutePlan(BaseModel):
    route_id: str
    assignments: List[RouteAssignment]
