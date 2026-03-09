from fraud_analyzer import check_document_template


def generate_report(analysis):

    risk = 0
    reasons = []

    id_type = analysis.get("id_type", "UNKNOWN")

    # ----------------------------
    # Tampering detection (ELA)
    # ----------------------------
    if analysis.get("ela_score", 0) > 18:
        risk += 25
        reasons.append("Possible image tampering detected")

    # ----------------------------
    # Noise anomaly
    # ----------------------------
    if analysis.get("noise_variance", 0) > 1200:
        risk += 10
        reasons.append("Unusual image noise")

    # ----------------------------
    # Layout validation
    # ----------------------------
    if analysis.get("layout_regions", 0) < 3:
        risk += 20
        reasons.append("Document layout inconsistent")

    # ----------------------------
    # Photo region validation
    # ----------------------------
    if not analysis.get("photo_region_detected", False) and id_type in ["AADHAAR", "PAN", "VOTER_ID"]:
        risk += 20
        reasons.append("Expected photo region missing")

    # ----------------------------
    # QR validation
    # ----------------------------
    if not analysis.get("qr_detected", False) and id_type == "AADHAAR":
        risk += 20
        reasons.append("Expected QR code missing")

    # ----------------------------
    # Aadhaar rules
    # ----------------------------
    if id_type == "AADHAAR":
        if not analysis.get("qr_detected", False):
            risk += 15
            reasons.append("Aadhaar should contain QR code")

    # ----------------------------
    # PAN rules
    # ----------------------------
    if id_type == "PAN":
        if not analysis.get("face_detected", False):
            risk += 10
            reasons.append("PAN card should contain photo")

    # ----------------------------
    # Driving Licence rules
    # ----------------------------
    if id_type == "DRIVING_LICENSE":
        if not analysis.get("valid_id_number", False):
            risk += 20
            reasons.append("Invalid licence number")

    # ----------------------------
    # Voter ID rules
    # ----------------------------
    if id_type == "VOTER_ID":
        if not analysis.get("face_detected", False):
            risk += 10
            reasons.append("Voter ID should contain photo")

    # ----------------------------
    # Unknown document
    # ----------------------------
    if id_type == "UNKNOWN":
        risk += 20
        reasons.append("Unknown document type")

    # ----------------------------
    # Template validation
    # ----------------------------
    template_risk, template_reasons = check_document_template(id_type, analysis)

    risk += template_risk
    reasons.extend(template_reasons)

    # ----------------------------
    # Final decision
    # ----------------------------
    status = "GENUINE"

    if risk >= 40:
        status = "SUSPICIOUS"

    return {
        "document_status": status,
        "risk_score": int(risk),
        "reasons": reasons,
        "analysis": analysis
    }