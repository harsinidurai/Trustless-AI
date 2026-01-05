from flask import Flask, request, jsonify
from flask_cors import CORS

from agents.sentinel import detect_pci_pii
from agents.coordinator import compliance_decision
from audit.blockchain import verify_chain

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.json.get("text", "")
    detection = detect_pci_pii(text)
    decision, audit_block = compliance_decision(detection)

    return jsonify({
        "detection": detection,
        "decision": decision,
        "audit_block": audit_block
    })

@app.route("/verify", methods=["GET"])
def verify():
    return jsonify({"chain_valid": verify_chain()})

@app.route("/", methods=["GET"])
def health():
    return jsonify({"message": "Agentic Compliance Backend Running"})

if __name__ == "__main__":
    app.run(debug=True)

