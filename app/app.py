from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Hello! Jenkins ECR Lambda CI/CD Pipeline",
        "status": "Application Running Successfully"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from mangum import Mangum

handler = Mangum(app, lifespan="off")
