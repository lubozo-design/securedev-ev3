from werkzeug.serving import WSGIRequestHandler
from vulnerable_xss_flask import app
from prometheus_flask_exporter import PrometheusMetrics

WSGIRequestHandler.version_string = lambda self: "SecureDev"
metrics = PrometheusMetrics(app)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
