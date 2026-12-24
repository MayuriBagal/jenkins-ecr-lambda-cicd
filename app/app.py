from flask import Flask, jsonify
import serverless_wsgi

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

def handler(event, context):
    return serverless_wsgi.handle_request(app, event, context)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
