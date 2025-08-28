from typing import Dict, Any, List

def get_realtime_traffic(points: List[list[float]]) -> Dict[str, Any]:
    """
    Stub traffic provider. Replace with Google/HERE/Mapbox integrations.
    """
    return {"provider": "mock", "congestion_index": 0.35, "points": points}
