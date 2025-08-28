from typing import List, Dict, Any, Optional
from pydantic import BaseModel

class AuditRequest(BaseModel):
    parcel_id: str
    event: str
    actor: str
    timestamp: Optional[int] = None
    meta: Optional[Dict[str, Any]] = None
    chain_of_custody: Optional[List[str]] = None
    anomalies_detected: Optional[List[str]] = None

class AuditRecord(BaseModel):
    parcel_id: str
    blockchain_hash: str
    chain_of_custody: List[str]
    anomalies_detected: List[str]
    compliance_status: str
    raw: Dict[str, Any]
