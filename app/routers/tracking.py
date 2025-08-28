from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.tracker import connection_manager
from app.models.tracking import TrackEvent, TrackPushAck

router = APIRouter()

@router.websocket("/ws")
async def tracking_ws(ws: WebSocket):
    await connection_manager.connect(ws)
    try:
        while True:
            data = await ws.receive_json()
            event = TrackEvent(**data)
            await connection_manager.broadcast(event)
    except WebSocketDisconnect:
        connection_manager.disconnect(ws)

@router.post("/push", response_model=TrackPushAck)
async def push_status(event: TrackEvent):
    await connection_manager.broadcast(event)
    return TrackPushAck(ok=True)
