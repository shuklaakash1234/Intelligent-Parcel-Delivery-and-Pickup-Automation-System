from fastapi import APIRouter, HTTPException
from app.services.audit_service import audit_parcel_event, get_audit_record
from app.models.audit import AuditRequest, AuditRecord

router = APIRouter()

@router.post("/record", response_model=AuditRecord)
def record_audit(req: AuditRequest):
    return audit_parcel_event(req)

@router.get("/{parcel_id}", response_model=AuditRecord)
def get_audit(parcel_id: str):
    rec = get_audit_record(parcel_id)
    if not rec:
        raise HTTPException(status_code=404, detail="No audit found")
    return rec
