import hashlib
import time
from app.models.parcel import ParcelScanResult, RecognitionResult
from app.utils.image_preprocess import basic_preprocess

def _fake_barcode(bytes_data: bytes) -> str:
    # fallback: deterministic fake barcode from hash
    return hashlib.sha256(bytes_data).hexdigest()[:13]

def process_parcel_image(image_bytes: bytes, filename: str | None = None) -> ParcelScanResult:
    t0 = time.perf_counter()
    # preprocess (stub – just returns same bytes + fake metrics)
    _ = basic_preprocess(image_bytes)

    # Try to “decode” (stub). In a real impl, call pyzbar / zxing / custom CNN.
    barcode = _fake_barcode(image_bytes)
    barcode_type = "EAN-13"
    ocr_text = ""  # put OCR text here if using Tesseract/EasyOCR
    processing_ms = int((time.perf_counter() - t0) * 1000)

    rec = RecognitionResult(
        barcode_data=barcode,
        barcode_type=barcode_type,
        confidence_score=0.98,
        address_extracted={
            "street": "123 Main St",
            "city": "San Francisco",
            "postal_code": "94102",
            "coordinates": [37.7749, -122.4194],
        },
        processing_time_ms=processing_ms,
    )

    # parcel id could be timestamp + barcode
    parcel_id = f"PRC-{int(time.time())}-{barcode[:6]}"

    return ParcelScanResult(
        parcel_id=parcel_id,
        recognition_result=rec,
        route_assignment=None,
        tracking_data=None,
        audit_trail=None,
        performance_metrics={
            "scan_latency_ms": processing_ms,
            "route_optimization_time_ms": 0,
            "api_response_time_ms": 0,
        },
        filename=filename,
    )
