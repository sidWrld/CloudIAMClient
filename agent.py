"""
client.py — Mock client: receives login from stub, forwards to cloud, returns verdict.
Run: python client.py
"""

import requests
from flask import Flask, request, jsonify

app = Flask(__name__)
CLOUD = "http://localhost:5000/verify"

@app.route("/login", methods=["POST"])
def login():
    payload = request.get_json()
    print(f"[client] Received from stub: {payload}")
    r = requests.post(CLOUD, json=payload, timeout=5)
    verdict = r.json()
    print(f"[client] Cloud verdict: {verdict}")
    return jsonify(verdict)

if __name__ == "__main__":
    print("Mock client running on http://localhost:5001")
    app.run(port=5001)
