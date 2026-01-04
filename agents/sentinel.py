# agents/sentinel.py
import re
from datetime import datetime

class SentinelAgent:
    def __init__(self):
        self.pci_patterns = {
            "credit_card": r"\b(?:\d[ -]*?){13,16}\b"
        }
        self.pii_patterns = {
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            "phone": r"\b\d{10}\b"
        }

    def scan(self, text):
        findings = []

        for label, pattern in self.pci_patterns.items():
            if re.search(pattern, text):
                findings.append({"type": "PCI", "label": label})

        for label, pattern in self.pii_patterns.items():
            if re.search(pattern, text):
                findings.append({"type": "PII", "label": label})

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "findings": findings,
            "risk_level": "HIGH" if findings else "LOW"
        }
