# AI ID Document Fraud Detection System

## Overview

This project is an **AI-powered ID document verification prototype** that analyzes uploaded identity documents and generates a **fraud risk report** indicating whether the document is **genuine or suspicious**.

The system combines **computer vision, OCR, document template analysis, and AI classification** to detect potential forgery or tampering in identity documents.

The goal of the project is to demonstrate:

* Understanding of fraud detection workflows
* Integration of multiple AI tools
* Image analysis and document verification techniques
* Structured fraud risk reporting

---

# Features

### Document Upload

Users can upload an **ID document image (JPEG / PNG)** through a modern web interface.

### OCR Text Extraction

The system extracts text from the document using **Tesseract OCR** to identify key fields such as:

* Name
* ID number
* Date of birth
* Issuing authority

### Document Type Detection

The system attempts to identify the document type using:

* OCR keyword detection
* CLIP vision-language model

Supported ID types include:

* Aadhaar Card
* PAN Card
* Passport
* Driving Licence
* Voter ID
* Health ID (ABHA)
* Ration Card

### Image Tampering Detection

Forgery detection uses multiple image analysis techniques:

**Error Level Analysis (ELA)**
Detects areas of the image that were modified after compression.

**Noise Variance Detection**
Detects abnormal image noise which may indicate editing.

**Edge Analysis**
Detects inconsistencies in edges and boundaries.

### Layout Analysis

The system analyzes document structure including:

* Layout regions
* Photo presence
* QR code detection

### Template Validation

Each document type has expected structural rules.

Example:

**Aadhaar Card**

* Must contain QR code
* Must contain photo

**PAN Card**

* Must contain photo
* Must contain valid ID number format

**Driving Licence**

* Must contain licence number

### Fraud Risk Scoring

The system calculates a **risk score** based on detected anomalies.

Example scoring factors:

* Tampering detection
* Missing required elements
* Invalid fields
* Abnormal noise
* Layout inconsistencies

### Fraud Report Generation

The system returns a structured report containing:

* Document status (GENUINE / SUSPICIOUS)
* Risk score
* Reasons for suspicion
* Full analysis metrics

---

# System Architecture

```
Frontend (React + Material UI)
        |
        |
FastAPI Backend
        |
        |
Fraud Analyzer Module
        |
        |--- OCR (Tesseract)
        |--- Image Processing (OpenCV)
        |--- ELA Forgery Detection
        |--- Layout Detection
        |--- QR Detection
        |--- CLIP Model Classification
        |
Report Generator
        |
Fraud Risk Report
```

---

# Technology Stack

### Frontend

* React
* Vite
* Material UI
* Axios

### Backend

* FastAPI
* Python

### AI / Image Processing

* OpenCV
* Tesseract OCR
* Transformers (CLIP model)
* NumPy
* PIL (Pillow)

---

# Project Structure

```
id_fraud_detector/
│
├── backend
│   ├── main.py
│   ├── fraud_analyzer.py
│   ├── report_generator.py
│   └── uploads/
│
├── frontend
│   ├── src
│   │   ├── components
│   │   │   ├── UploadCard.jsx
│   │   │   ├── ResultCard.jsx
│   │   │   └── RiskBar.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   └── package.json
│
└── README.md
```

---

# Installation

## 1. Clone Repository

```
git clone https://github.com/yourusername/id-fraud-detector.git
cd id-fraud-detector
```

---

# Backend Setup

### Create Virtual Environment

```
python -m venv venv
```

Activate:

Windows

```
venv\Scripts\activate
```

Linux / Mac

```
source venv/bin/activate
```

---

### Install Backend Dependencies

```
pip install fastapi
pip install uvicorn
pip install opencv-python
pip install pytesseract
pip install pillow
pip install numpy
pip install torch
pip install transformers
pip install python-multipart
```

---

### Install Tesseract OCR

Download and install:

https://github.com/tesseract-ocr/tesseract

Then set path in code:

```
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

### Run Backend

```
uvicorn main:app --reload
```

API will run at:

```
http://127.0.0.1:8000
```

Swagger API Docs:

```
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

Navigate to frontend folder:

```
cd frontend
```

Install dependencies:

```
npm install
npm install axios
npm install @mui/material @mui/icons-material
npm install @emotion/react @emotion/styled
```

Run frontend:

```
npm run dev
```

Application will run at:

```
http://localhost:5173
```

---

# Example API Response

```
{
  "message": "Fraud analysis completed",
  "report": {
    "document_status": "SUSPICIOUS",
    "risk_score": 65,
    "reasons": [
      "Possible image tampering detected",
      "QR code missing"
    ],
    "analysis": {
      "ela_score": 24,
      "noise_variance": 1400,
      "face_detected": true,
      "qr_detected": false
    }
  }
}
```

---

# Future Improvements

Potential improvements for production systems include:

* Deep learning forgery detection models
* ID template database
* Face verification with selfie matching
* Fraud heatmap visualization
* Blockchain identity verification
* Real KYC workflow integration

---

# Disclaimer

This project is a **prototype demonstration for educational and research purposes**.
It does not guarantee 100% accuracy and should not be used as the sole method for identity verification.
