# DevOps Info Service

A lightweight Python web service built with Flask that exposes service metadata, host system information, runtime uptime metrics, and a health check endpoint for container orchestration and observability labs.

## Prerequisites

- Python 3.12+ (tested on Python 3.12/3.13)
- Windows, macOS, or Linux

## Installation

```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
Use code with caution.

Running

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
Use code with caution.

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


### Quick Final Steps
1. Paste this into **`app_python/README.md`** and press **`Ctrl + S`** (and ensure **`app_python/.gitignore`** is also saved with `Ctrl + S`).
2. Run these 3 commands in your VS Code terminal:
   ```powershell
   git add -f app_python/.gitignore app_python/README.md
   git commit -m "Add README and gitignore for Lab 1"
   git push
3. Open your GitHub Pull Request (https://github.com), click Create pull request → Merge pull request → Confirm merge, and then run git checkout master and git pull origin master in your terminal.
