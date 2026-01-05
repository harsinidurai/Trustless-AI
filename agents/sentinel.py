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
        pci_found = []
        pii_found = []

        for label, pattern in self.pci_patterns.items():
            if re.search(pattern, text):
                pci_found.append(label)

        for label, pattern in self.pii_patterns.items():
            if re.search(pattern, text):
                pii_found.append(label)

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "pci_detected": bool(pci_found),
            "pii_detected": bool(pii_found),
            "pci_examples": pci_found,
            "pii_examples": pii_found
        }


def detect_pci_pii(text):
    agent = SentinelAgent()
    return agent.scan(text)
