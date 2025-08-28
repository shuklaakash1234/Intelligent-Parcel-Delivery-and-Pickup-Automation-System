from fastapi import APIRouter
from app.models.route import RouteRequest, RoutePlan
from app.services.route_engine import build_route_plan

router = APIRouter()

@router.post("/optimize", response_model=RoutePlan)
def optimize_route(req: RouteRequest):
    return build_route_plan(req)
