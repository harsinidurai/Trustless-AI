from audit.blockchain import add_audit_entry

def compliance_decision(detection_output):
    if detection_output["pci_detected"]:
        risk = "HIGH"
        action = "Mask or tokenize card data"
    elif detection_output["pii_detected"]:
        risk = "MEDIUM"
        action = "Apply data minimization"
    else:
        risk = "LOW"
        action = "No action required"

    decision = {
        "risk_level": risk,
        "recommended_action": action,
        "sentinel_findings": detection_output
    }

    audit_block = add_audit_entry(decision)
    return decision, audit_block
