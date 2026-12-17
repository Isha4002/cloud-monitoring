import os
import time
import random
from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUESTS = Counter("demo_http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"])
LATENCY = Histogram("demo_http_request_duration_seconds", "Request duration", ["endpoint"])
SIMULATED_LOAD = Gauge("demo_simulated_load_percent", "Simulated application load percentage")
START_TIME = time.time()

@app.before_request
def before_request():
    # Keep the demo simple: request metrics are recorded in each route below.
    pass

@app.get("/")
def home():
    start = time.time()
    time.sleep(random.uniform(0.02, 0.12))
    REQUESTS.labels("GET", "/", "200").inc()
    LATENCY.labels("/").observe(time.time() - start)
    return jsonify({
        "message": "Cloud Monitoring Demo API is running",
        "endpoints": ["/health", "/metrics", "/work"],
    })

@app.get("/health")
def health():
    REQUESTS.labels("GET", "/health", "200").inc()
    return jsonify({"status": "healthy", "uptime_seconds": round(time.time() - START_TIME, 2)})

@app.get("/work")
def work():
    start = time.time()
    time.sleep(random.uniform(0.1, 0.7))
    REQUESTS.labels("GET", "/work", "200").inc()
    LATENCY.labels("/work").observe(time.time() - start)
    SIMULATED_LOAD.set(random.uniform(10, 95))
    return jsonify({"result": "work completed", "note": "This endpoint adds variable latency for dashboard demos."})

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
