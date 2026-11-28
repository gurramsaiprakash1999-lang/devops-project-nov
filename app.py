from flask import Flask, jsonify, render_template_string
import platform
import socket
import datetime
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Docker & Kubernetes Simple Architecture Scenario</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: #0d1117;
            color: #c9d1d9;
            font-family: 'Segoe UI', sans-serif;
        }
        .card-custom {
            background: #161b22;
            border: 1px solid #30363d;
            border-radius: 12px;
        }
        .status-badge {
            color: #4ade80;
            background: rgba(34, 197, 94, 0.15);
            border: 1px solid #22c55e;
            border-radius: 20px;
            padding: 6px 16px;
        }
        .arch-box {
            background: #0d1117;
            border: 1px dashed #38bdf8;
            border-radius: 10px;
            padding: 16px;
        }
        .arch-arrow {
            color: #38bdf8;
            font-size: 1.4rem;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <nav class="navbar border-bottom border-secondary mb-5 py-3">
        <div class="container">
            <span class="navbar-brand text-info fw-bold">Docker &amp; Kubernetes Simple Architecture Scenario</span>
            <span class="status-badge">{{ info.runtime_env }} Active</span>
        </div>
    </nav>

    <main class="container">
        <div class="text-center mb-5">
            <h1 class="text-info fw-bold">Containerized Flask Application</h1>
            <p class="text-secondary">Demonstrating Docker Container &amp; Kubernetes Pod Architecture</p>
        </div>

        <!-- Architecture Flow Overview -->
        <div class="card-custom p-4 mb-5">
            <h5 class="text-info mb-3">Architecture Flow</h5>
            <div class="row align-items-center text-center g-3">
                <div class="col-md-3">
                    <div class="arch-box">
                        <div class="fw-bold text-light">1. Docker Image</div>
                        <small class="text-secondary">{{ info.image_name }}</small>
                    </div>
                </div>
                <div class="col-md-1 arch-arrow">&rarr;</div>
                <div class="col-md-4">
                    <div class="arch-box">
                        <div class="fw-bold text-light">2. Kubernetes Pod</div>
                        <small class="text-secondary">{{ info.pod_name }} ({{ info.namespace }})</small>
                    </div>
                </div>
                <div class="col-md-1 arch-arrow">&rarr;</div>
                <div class="col-md-3">
                    <div class="arch-box">
                        <div class="fw-bold text-light">3. Worker Node</div>
                        <small class="text-secondary">{{ info.node_name }}</small>
                    </div>
                </div>
            </div>
        </div>

        <!-- Runtime & Cluster Details -->
        <div class="row g-4">
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Runtime Environment</h6>
                    <h4>{{ info.runtime_env }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Container / Pod Name</h6>
                    <h4>{{ info.pod_name }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Container / Pod IP</h6>
                    <h4>{{ info.ip }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Kubernetes Namespace</h6>
                    <h4>{{ info.namespace }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Cluster Node Name</h6>
                    <h4>{{ info.node_name }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Container OS / Kernel</h6>
                    <h4>{{ info.os }}</h4>
                </div>
            </div>
            <div class="col-md-6">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Docker Image Tag</h6>
                    <h4>{{ info.image_name }}</h4>
                </div>
            </div>
            <div class="col-md-6">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Server Time (UTC)</h6>
                    <h4>{{ info.time }}</h4>
                </div>
            </div>
        </div>
    </main>
</body>
</html>
"""


def detect_runtime():
    if os.getenv("KUBERNETES_SERVICE_HOST"):
        return "Kubernetes Pod (Docker Container)"
    if os.path.exists("/.dockerenv"):
        return "Standalone Docker Container"
    return "Local Host Process"


def architecture_details():
    hostname = socket.gethostname()
    try:
        pod_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        pod_ip = "Unavailable"

    return {
        "runtime_env": detect_runtime(),
        "image_name": os.getenv("IMAGE_NAME", "flask-k8s-demo:latest"),
        "pod_name": os.getenv("HOSTNAME", hostname),
        "namespace": os.getenv("POD_NAMESPACE", "default"),
        "node_name": os.getenv("NODE_NAME", "docker-desktop / local-node"),
        "ip": pod_ip,
        "os": f"{platform.system()} {platform.release()}",
        "time": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    }


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE, info=architecture_details())


@app.route("/info")
def info():
    return jsonify(architecture_details()), 200


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
