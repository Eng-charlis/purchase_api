from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/api/pay", methods=["POST"])
def pay():
    data = request.json
    print("Payment request received:", data)
    return jsonify({"status": "success", "data": data})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
