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
    <title>Kubernetes Simple Scenario</title>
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
    </style>
</head>
<body>
    <nav class="navbar border-bottom border-secondary mb-5 py-3">
        <div class="container">
            <span class="navbar-brand text-info fw-bold">Kubernetes Simple Scenario</span>
            <span class="status-badge">Pod Running</span>
        </div>
    </nav>

    <main class="container">
        <div class="text-center mb-5">
            <h1 class="text-info fw-bold">Flask Application</h1>
            <p class="text-secondary">Simple application running inside a Kubernetes Pod</p>
        </div>

        <div class="row g-4">
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Pod Name</h6>
                    <h4>{{ info.pod_name }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Pod IP</h6>
                    <h4>{{ info.ip }}</h4>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Namespace</h6>
                    <h4>{{ info.namespace }}</h4>
                </div>
            </div>
            <div class="col-md-6">
                <div class="card-custom p-4 h-100">
                    <h6 class="text-secondary text-uppercase">Node Name</h6>
                    <h4>{{ info.node_name }}</h4>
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


def pod_details():
    hostname = socket.gethostname()
    try:
        pod_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        pod_ip = "Unavailable"

    return {
        "pod_name": os.getenv("HOSTNAME", hostname),
        "namespace": os.getenv("POD_NAMESPACE", "default"),
        "node_name": os.getenv("NODE_NAME", "local-machine"),
        "ip": pod_ip,
        "os": f"{platform.system()} {platform.release()}",
        "time": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    }


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE, info=pod_details())


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
