from flask import Flask, request, jsonify
from datetime import datetime, timezone
import time

app = Flask(__name__)

alerts = []

# ===============================
# POST ALERT
# ===============================
@app.route("/alert", methods=["POST"])
def receive_alert():
    data = request.json

    # Ensure timestamp exists
    if "timestamp" not in data:
        data["timestamp"] = datetime.now(timezone.utc).isoformat()

    alerts.append(data)

    return jsonify({"status": "received"})


# ===============================
# GET ALERTS (AUTO-EXPIRE OLD)
# ===============================
@app.route("/alerts", methods=["GET"])
def get_alerts():
    global alerts

    now = datetime.now(timezone.utc)

    # Keep only alerts from last 60 seconds
    alerts = [
        alert for alert in alerts
        if (now - datetime.fromisoformat(alert["timestamp"].replace("Z", "+00:00"))).total_seconds() < 60
    ]

    return jsonify(alerts)


# ===============================
# CLEAR ALERTS MANUALLY
# ===============================
@app.route("/clear", methods=["GET"])
def clear_alerts():
    global alerts
    alerts = []
    return jsonify({"message": "All alerts cleared"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
