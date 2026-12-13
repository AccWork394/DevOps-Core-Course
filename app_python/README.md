# DevOps Info Service

A lightweight Python web service built with Flask that exposes service metadata, host system information, runtime uptime metrics, and a health check endpoint for container orchestration and observability labs.

## Prerequisites

- Python 3.12+ (tested on Python 3.12/3.13)
- Docker Engine 23+ / Docker Desktop (for containerized execution)

## Installation

python -m venv venv
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
Use code with caution.

Running Locally

Start with default settings (0.0.0.0:5000):
bash
python app.py
Use code with caution.
Start with a custom port:
bash
# Linux/macOS:
HOST=127.0.0.1 PORT=8080 python app.py

# Windows PowerShell:
\$env:PORT="8080"; python app.py


Docker
Pull from GitHub Container Registry (GHCR)

docker pull ghcr.io/accwork394/devops-info-service:1.0.0
docker run -d --name devops-info -p 5000:5000 ghcr.io/accwork394/devops-info-service:1.0.0


Build Locally

docker build -t devops-info-service:1.0.0 ./app_python
docker run -d --name devops-info -p 5000:5000 -e PORT=5000 devops-info-service:1.0.0

API Endpoints

Method	Path	Description
GET
	/	Returns JSON with service, system, runtime, request, and endpoint metadata
GET
	/health	Returns JSON health probe (status, timestamp, uptime_seconds) with HTTP 200


Configuration

Variable	Default	Purpose
HOST
	0.0.0.0	Network interface to bind the server to
PORT
	5000	TCP port the HTTP server listens on
DEBUG
	False	Enables Flask debug mode when set to "true"
