"""
Inference pipeline for OCR + barcode detection (stub).
"""

import torch
import cv2
import pytesseract

from ml.vision.train_ocr import SimpleOCR

def load_model(path="ml/vision/models/cnn_ocr.pth"):
    model = SimpleOCR()
    model.load_state_dict(torch.load(path, map_location="cpu"))
    model.eval()
    return model

def infer_text_from_image(image_path: str) -> str:
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    return text.strip()

if __name__ == "__main__":
    txt = infer_text_from_image("sample_label.png")
    print("Extracted text:", txt)
