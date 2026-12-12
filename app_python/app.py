import logging
import os
import platform
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify, request

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

SERVICE_NAME = "devops-info-service"
SERVICE_VERSION = "1.0.0"
SERVICE_DESCRIPTION = "DevOps Info Service reporting runtime and host metadata"
FRAMEWORK = "Flask"
START_TIME = datetime.now(timezone.utc)


def get_uptime():
    now = datetime.now(timezone.utc)
    delta = now - START_TIME
    total_seconds = int(delta.total_seconds())

    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    parts = []
    if hours > 0:
        parts.append(f"{hours} hour{'s' if hours != 1 else ''}")
    if minutes > 0:
        parts.append(f"{minutes} minute{'s' if minutes != 1 else ''}")
    if not parts:
        parts.append(f"{seconds} second{'s' if seconds != 1 else ''}")

    return {
        "uptime_seconds": total_seconds,
        "uptime_human": ", ".join(parts),
        "current_time": now.isoformat(),
        "timezone": "UTC",
    }


def get_system_info():
    return {
        "hostname": socket.gethostname(),
        "platform": platform.system(),
        "platform_version": platform.version(),
        "architecture": platform.machine(),
        "cpu_count": os.cpu_count(),
        "python_version": platform.python_version(),
    }


@app.route("/", methods=["GET"])
def index():
    logger.info("Handling request for / from %s", request.remote_addr)
    return jsonify(
        {
            "service": {
                "name": SERVICE_NAME,
                "version": SERVICE_VERSION,
                "description": SERVICE_DESCRIPTION,
                "framework": FRAMEWORK,
            },
            "system": get_system_info(),
            "runtime": get_uptime(),
            "request": {
                "client_ip": request.remote_addr,
                "user_agent": request.headers.get("User-Agent", "Unknown"),
                "method": request.method,
                "path": request.path,
            },
            "endpoints": [
                {
                    "path": "/",
                    "method": "GET",
                    "description": "Service, system, runtime, and request metadata",
                },
                {
                    "path": "/health",
                    "method": "GET",
                    "description": "Health check probe endpoint",
                },
            ],
        }
    )


@app.route("/health", methods=["GET"])
def health():
    now = datetime.now(timezone.utc)
    uptime_seconds = int((now - START_TIME).total_seconds())
    return (
        jsonify(
            {
                "status": "healthy",
                "timestamp": now.isoformat(),
                "uptime_seconds": uptime_seconds,
            }
        ),
        200,
    )


@app.errorhandler(404)
def not_found(error):
    logger.warning("404 Not Found: %s", request.path)
    return jsonify({"error": "Not Found", "status": 404, "path": request.path}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.error("500 Internal Server Error: %s", error)
    return jsonify({"error": "Internal Server Error", "status": 500}), 500


if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"

    logger.info("Starting %s on %s:%s (debug=%s)", SERVICE_NAME, host, port, debug)
    app.run(host=host, port=port, debug=debug)
