from math import hypot
from typing import List
from app.models.route import RouteRequest, RoutePlan, RouteAssignment

def _distance(a: List[float], b: List[float]) -> float:
    return hypot(a[0]-b[0], a[1]-b[1])

def _nearest_neighbor(order: list[List[float]], start: list[float]) -> list[int]:
    n = len(order)
    unvisited = set(range(n))
    route = []
    current = start
    while unvisited:
        idx = min(unvisited, key=lambda i: _distance(current, order[i]))
        route.append(idx)
        current = order[idx]
        unvisited.remove(idx)
    return route

def build_route_plan(req: RouteRequest) -> RoutePlan:
    # very simple heuristic plan
    coords = [s.coordinates for s in req.stops]
    indices = _nearest_neighbor(coords, req.start.coordinates)
    assignments: list[RouteAssignment] = []
    for pos, idx in enumerate(indices, start=1):
        stop = req.stops[idx]
        assignments.append(RouteAssignment(
            driver_id=req.driver_id,
            route_id=req.route_id,
            position_in_route=pos,
            estimated_delivery=stop.eta or req.start_time,
            priority_level=stop.priority or "standard",
            optimization_score=max(0.7, 1.0 - 0.02*pos),
            stop=stop
        ))
    return RoutePlan(route_id=req.route_id, assignments=assignments)
