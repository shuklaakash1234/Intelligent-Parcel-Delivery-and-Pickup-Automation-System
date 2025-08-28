import hashlib
import json
import time
from app.models.audit import AuditRequest, AuditRecord
from app.utils.db import db

def _block_hash(payload: dict) -> str:
    h = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return "0x" + h[:32]

def audit_parcel_event(req: AuditRequest) -> AuditRecord:
    block = {
        "parcel_id": req.parcel_id,
        "event": req.event,
        "actor": req.actor,
        "timestamp": req.timestamp or int(time.time()),
        "meta": req.meta or {},
    }
    block_hash = _block_hash(block)
    record = AuditRecord(
        parcel_id=req.parcel_id,
        blockchain_hash=block_hash,
        chain_of_custody=req.chain_of_custody or [],
        anomalies_detected=req.anomalies_detected or [],
        compliance_status="verified",
        raw=block,
    )
    db.audit[req.parcel_id] = record.model_dump()
    return record

def get_audit_record(parcel_id: str) -> AuditRecord | None:
    data = db.audit.get(parcel_id)
    return AuditRecord(**data) if data else None
