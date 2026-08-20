from flask import Flask, request, jsonify
import hashlib
import os

app = Flask(__name__)

VERIFICATION_TOKEN = os.environ.get("EBAY_VERIFICATION_TOKEN", "")
ENDPOINT_URL = os.environ.get("EBAY_ENDPOINT_URL", "")

@app.get("/")
def home():
    return "eBay account-deletion endpoint is running", 200

@app.get("/ebay/account-deletion")
def challenge():
    challenge_code = request.args.get("challenge_code", "")
    if not challenge_code:
        return jsonify({"error": "missing challenge_code"}), 400
    if not VERIFICATION_TOKEN or not ENDPOINT_URL:
        return jsonify({"error": "server not configured"}), 500

    value = challenge_code + VERIFICATION_TOKEN + ENDPOINT_URL
    challenge_response = hashlib.sha256(value.encode("utf-8")).hexdigest()
    return jsonify({"challengeResponse": challenge_response}), 200

@app.post("/ebay/account-deletion")
def notification():
    return "", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
