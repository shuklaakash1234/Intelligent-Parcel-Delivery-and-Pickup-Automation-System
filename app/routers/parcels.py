from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.vision_service import process_parcel_image
from app.models.parcel import ParcelScanResult, ParcelCreateResponse
from app.utils.db import db

router = APIRouter()

@router.post("/scan", response_model=ParcelScanResult)
async def scan_parcel(image: UploadFile = File(...)):
    if not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file.")
    content = await image.read()
    result = process_parcel_image(content, filename=image.filename)
    # store a minimal record
    parcel_id = result.parcel_id
    db.parcels[parcel_id] = result.model_dump()
    return result

@router.post("/", response_model=ParcelCreateResponse)
async def create_parcel(record: ParcelScanResult):
    db.parcels[record.parcel_id] = record.model_dump()
    return ParcelCreateResponse(parcel_id=record.parcel_id, saved=True)

@router.get("/{parcel_id}", response_model=ParcelScanResult)
async def get_parcel(parcel_id: str):
    data = db.parcels.get(parcel_id)
    if not data:
        raise HTTPException(status_code=404, detail="Parcel not found")
    return ParcelScanResult(**data)
