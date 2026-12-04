
from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST

# Count the total number of requests
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of application requests"
)


def create_app():
    app = Flask(__name__)

    @app.before_request
    def count_requests():
        REQUEST_COUNT.inc()

    @app.route("/")
    def home():
        return jsonify({
            "message": "CIA-3 DevOps Application is running!",
            "status": "success"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        })

    @app.route("/metrics")
    def metrics():
        return generate_latest(), 200, {
            "Content-Type": CONTENT_TYPE_LATEST
        }

    return app
