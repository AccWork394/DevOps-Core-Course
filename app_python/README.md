[![Python CI](https://github.com/AccWork394/DevOps-Core-Course/actions/workflows/python-ci.yml/badge.svg)](https://github.com/AccWork394/DevOps-Core-Course/actions/workflows/python-ci.yml)

# DevOps Info Service

A lightweight Python web service built with Flask that exposes service metadata, host system information, runtime uptime metrics, and a health check endpoint for container orchestration and observability labs.

## Prerequisites

- Python 3.12+ (tested on Python 3.12 and 3.13)
- Docker Engine 23+ / Docker Desktop (for containerized execution)

## Installation & Testing

```bash
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt -r requirements-dev.txt
ruff check .
pytest -q --strict-markers
```

## Running Locally

Start with default settings (`0.0.0.0:5000`):

```bash
python app.py
```

Start with a custom port:

```bash
# Linux/macOS:
HOST=127.0.0.1 PORT=8080 python app.py

# Windows PowerShell:
$env:PORT="8080"; python app.py
```

## Docker

Pull from GitHub Container Registry (GHCR):

```bash
docker pull ghcr.io/accwork394/devops-info-service:1.0.0
docker run -d --name devops-info -p 5000:5000 ghcr.io/accwork394/devops-info-service:1.0.0
```

Build locally:

```bash
docker build -t devops-info-service:1.0.0 ./app_python
docker run -d --name devops-info -p 5000:5000 -e PORT=5000 devops-info-service:1.0.0
```

## API Endpoints

| Method | Path | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Returns JSON with `service`, `system`, `runtime`, `request`, and `endpoints` metadata |
| `GET` | `/health` | Returns JSON health probe (`status`, `timestamp`, `uptime_seconds`) with HTTP `200` |
| `ANY` | Unknown route | Returns JSON `404` error payload (`error`, `status`, `path`) |

## Configuration

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `HOST` | `0.0.0.0` | Network interface to bind the server to |
| `PORT` | `5000` | TCP port the HTTP server listens on |
| `DEBUG` | `False` | Enables Flask debug mode when set to `"true"` |

## CI & Container Pipeline

- Workflow: `.github/workflows/python-ci.yml` — runs `ruff` and `pytest` across Python `3.12` and `3.13`, gates on a Trivy filesystem scan (`HIGH,CRITICAL`), and builds/publishes `ghcr.io/<owner>/devops-info-service` with `git-<sha>` and `latest` tags on default-branch pushes.

## Lab Documentation

- [Lab 1 — Web Application](docs/LAB01.md)
- [Lab 2 — Containerization](docs/LAB02.md)
- [Lab 3 — Continuous Integration](docs/LAB03.md)
Stage, Commit, and Push
Once you paste that into app_python/README.md, run this in PowerShell from C:\Users\LS\OneDrive\Documents\DevOps-Core-Course\DevOps-Core-Course:

PowerShell
git add -f app_python/README.md app_python/docs/LAB03.md
git status
git commit -m "docs(lab3): clean up app_python README and add LAB03 report"
git push