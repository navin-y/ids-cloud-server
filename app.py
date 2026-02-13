from flask import Flask, request, jsonify

app = Flask(__name__)
alerts = []

@app.route("/alert", methods=["POST"])
def receive_alert():
    data = request.json
    alerts.append(data)
    return jsonify({"status": "received"}), 200

@app.route("/alerts", methods=["GET"])
def get_alerts():
    return jsonify(alerts), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
