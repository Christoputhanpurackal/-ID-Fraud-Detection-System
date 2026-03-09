import cv2
import pytesseract
import numpy as np
from PIL import Image, ImageChops
import torch
from transformers import CLIPProcessor, CLIPModel
import os
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def convert_numpy(obj):
    if isinstance(obj, np.generic):
        return obj.item()
    return obj


# ----------------------------
# Load CLIP model once
# ----------------------------
clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
clip_model.eval()


# ----------------------------
# Document Classification
# ----------------------------
def detect_document_type(image_path):

    image = Image.open(image_path)

    labels = [
        "an ID card",
        "a passport",
        "a driving license",
        "a random photo",
        "a document"
    ]

    inputs = clip_processor(text=labels, images=image, return_tensors="pt", padding=True)

    with torch.no_grad():
        outputs = clip_model(**inputs)

    probs = outputs.logits_per_image.softmax(dim=1).detach().numpy()[0]

    return {label: float(prob) for label, prob in zip(labels, probs)}


# ----------------------------
# Error Level Analysis
# ----------------------------
def ela_score(image_path):

    original = Image.open(image_path).convert("RGB")

    temp = "temp_ela.jpg"

    original.save(temp, "JPEG", quality=90)

    recompressed = Image.open(temp)

    diff = ImageChops.difference(original, recompressed)

    extrema = diff.getextrema()

    max_diff = max([ex[1] for ex in extrema])

    os.remove(temp)

    return float(max_diff)


# ----------------------------
# Field Validation
# ----------------------------
def validate_fields(text):

    aadhaar_pattern = r"\d{4}\s?\d{4}\s?\d{4}"
    pan_pattern = r"[A-Z]{5}[0-9]{4}[A-Z]"
    dob_pattern = r"\d{2}[-/]\d{2}[-/]\d{4}"

    return {
        "valid_id": re.search(aadhaar_pattern, text) is not None or
                    re.search(pan_pattern, text) is not None,
        "valid_dob": re.search(dob_pattern, text) is not None
    }


# ----------------------------
# ID Type Detection
# ----------------------------
def detect_id_type(text):

    text = text.lower()

    if "aadhaar" in text or "uidai" in text:
        return "AADHAAR"

    if "income tax department" in text or "permanent account number" in text:
        return "PAN"

    if "driving licence" in text or "transport" in text:
        return "DRIVING_LICENSE"

    if "election commission" in text or "epic" in text:
        return "VOTER_ID"

    if "passport" in text:
        return "PASSPORT"

    if "ration" in text:
        return "RATION_CARD"

    if "abha" in text or "health id" in text:
        return "HEALTH_ID"

    return "UNKNOWN"


# ----------------------------
# Layout Detection
# ----------------------------
def detect_layout(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)[1]

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    boxes = []

    for c in contours:

        x, y, w, h = cv2.boundingRect(c)

        area = w * h

        if area > 2000:
            boxes.append((x, y, w, h))

    return boxes


# ----------------------------
# Photo Detection
# ----------------------------
def detect_photo_region(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    face_model = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    detected = face_model.detectMultiScale(gray, 1.3, 5)

    return len(detected) > 0


# ----------------------------
# QR Detection
# ----------------------------
def detect_qr(image):

    detector = cv2.QRCodeDetector()

    data, bbox, _ = detector.detectAndDecode(image)

    return bbox is not None


# ----------------------------
# Template Validation
# ----------------------------
def check_document_template(id_type, analysis):

    template_score = 0
    template_reasons = []

    if id_type == "AADHAAR":

        if not analysis.get("qr_detected", False):
            template_score += 20
            template_reasons.append("Aadhaar template missing QR code")

        if not analysis.get("photo_region_detected", False):
            template_score += 20
            template_reasons.append("Aadhaar template missing photo")

    if id_type == "PAN":

        if not analysis.get("photo_region_detected", False):
            template_score += 20
            template_reasons.append("PAN card missing photo region")

        if not analysis.get("valid_id_number", False):
            template_score += 20
            template_reasons.append("PAN number format invalid")

    if id_type == "DRIVING_LICENSE":

        if not analysis.get("photo_region_detected", False):
            template_score += 15
            template_reasons.append("Driving licence missing photo")

    if id_type == "VOTER_ID":

        if not analysis.get("photo_region_detected", False):
            template_score += 15
            template_reasons.append("Voter ID missing photo")

    return template_score, template_reasons


# ----------------------------
# Main Analysis Function
# ----------------------------
def analyze_document(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return {"error": "Invalid image"}

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # OCR
    text = pytesseract.image_to_string(gray)

    id_type = detect_id_type(text)

    # Face detection
    face_model = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    faces = face_model.detectMultiScale(gray, 1.3, 5)

    face_detected = len(faces) > 0

    # QR detection
    qr_detected = detect_qr(image)

    # Noise analysis
    noise = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Edge score
    edges = cv2.Canny(gray, 100, 200)
    edge_score = edges.mean()

    # ELA
    ela = ela_score(image_path)

    # CLIP classification
    doc_type = detect_document_type(image_path)

    # Field validation
    fields = validate_fields(text)

    # Layout detection
    layout_boxes = detect_layout(image)

    # Photo region detection
    photo_region = detect_photo_region(image)

    return {
        "ocr_text": str(text[:200]),
        "id_type": id_type,
        "face_detected": bool(face_detected),
        "qr_detected": bool(qr_detected),
        "noise_variance": convert_numpy(noise),
        "edge_score": convert_numpy(edge_score),
        "ela_score": convert_numpy(ela),
        "valid_id_number": bool(fields["valid_id"]),
        "valid_dob": bool(fields["valid_dob"]),
        "layout_regions": len(layout_boxes),
        "photo_region_detected": photo_region,
        "document_probabilities": {k: convert_numpy(v) for k, v in doc_type.items()}
    }