# Lab 1 — DevOps Info Service Report

## 1. Framework Selection

For this service, I chose **Flask 3.1.3** because the application is a lightweight, read-only metadata and health-check microservice with no database or complex async I/O requirements. Flask provides minimal boilerplate, fast startup time, and straightforward routing, making it ideal for small containerized services in Kubernetes.

| Criteria | Flask 3.1 | FastAPI 0.136 | Django 5.2 |
| :--- | :--- | :--- | :--- |
| **Footprint** | Minimal (micro-framework) | Lightweight | Heavy (full-stack batteries included) |
| **Async Support** | Optional (WSGI default, async views supported) | Native ASGI async-first | Supported (ASGI), mostly sync ORM |
| **OpenAPI / Docs** | Requires extensions (e.g., Flasgger) | Built-in automatic Swagger & ReDoc | Requires third-party packages (DRF) |
| **Learning Curve** | Very low; quick to read and debug | Low to moderate (requires type hints/Pydantic) | Steep (ORM, migrations, settings overhead) |

## 2. Best Practices Applied

- **Exact Dependency Pinning:** Pinned `Flask==3.1.3` in `requirements.txt` to guarantee deterministic and reproducible builds across environments.
- **Environment-Based Configuration:** Read `HOST`, `PORT`, and `DEBUG` from environment variables with safe defaults and explicit lowercase boolean parsing so debug mode is never accidentally enabled in production.
- **Timezone-Aware Timestamps:** Used `datetime.now(timezone.utc)` consistently for uptime and ISO 8601 timestamps to prevent naive-vs-aware `TypeError` bugs.
- **Structured Logging & JSON Errors:** Configured standard `logging` at `INFO` level with timestamps instead of `print()`, and added JSON handlers for `404` and `500` responses so API clients always receive valid JSON.
- **Clean Repository Hygiene:** Added `.gitignore` to exclude `venv/`, `__pycache__/`, logs, and IDE folders from version control.

## 3. API Documentation

### `GET /`
Returns full service, host system, runtime, request, and endpoint metadata.

**Example Response (`200 OK`):**
```json
{
  "endpoints": [
    {"description": "Service, system, runtime, and request metadata", "method": "GET", "path": "/"},
    {"description": "Health check probe endpoint", "method": "GET", "path": "/health"}
  ],
  "request": {
    "client_ip": "127.0.0.1",
    "method": "GET",
    "path": "/",
    "user_agent": "curl/8.23.0"
  },
  "runtime": {
    "current_time": "2026-12-12T12:23:23.434530+00:00",
    "timezone": "UTC",
    "uptime_human": "1 minute",
    "uptime_seconds": 98
  },
  "service": {
    "description": "DevOps Info Service reporting runtime and host metadata",
    "framework": "Flask",
    "name": "devops-info-service",
    "version": "1.0.0"
  },
  "system": {
    "architecture": "AMD64",
    "cpu_count": 12,
    "hostname": "DESKTOP-CNC14RG",
    "platform": "Windows",
    "platform_version": "10.0.26300",
    "python_version": "3.12.10"
  }
}

GET /health

Lightweight liveness/readiness probe returning HTTP 200.
Example Response (200 OK):
json
{
  "status": "healthy",
  "timestamp": "2026-12-12T12:25:15.328100+00:00",
  "uptime_seconds": 210
}

4. Testing Evidence

# 1. Root endpoint
\$ curl.exe -s http://localhost:5000/
{"endpoints":[{"description":"Service, system, runtime, and request metadata","method":"GET","path":"/"},{"description":"Health check probe endpoint","method":"GET","path":"/health"}],"request":{"client_ip":"127.0.0.1","method":"GET","path":"/","user_agent":"curl/8.23.0"},"runtime":{"current_time":"2026-12-12T12:23:23.434530+00:00","timezone":"UTC","uptime_human":"1 minute","uptime_seconds":98},"service":{"description":"DevOps Info Service reporting runtime and host metadata","framework":"Flask","name":"devops-info-service","version":"1.0.0"},"system":{"architecture":"AMD64","cpu_count":12,"hostname":"DESKTOP-CNC14RG","platform":"Windows","platform_version":"10.0.26300","python_version":"3.12.10"}}

# 2. Health endpoint
\$ curl.exe -s http://localhost:5000/health
{"status":"healthy","timestamp":"2026-12-12T12:25:15.328100+00:00","uptime_seconds":210}

# 3. 404 Error handler
\$ curl.exe -s -o NUL -w "HTTP %{http_code}\n" http://localhost:5000/nope
HTTP 404

# 4. Custom port configuration
\$ \$env:PORT="8080"; python app.py
\$ curl.exe -s http://localhost:8080/health
{"status":"healthy","timestamp":"2026-12-12T12:26:42.955000+00:00","uptime_seconds":37}


5. Challenges & Solutions

• Challenge: On Windows PowerShell, curl is aliased to Invoke-WebRequest (which prompts for script parsing and behaves differently from standard curl), and environment variables use $env:PORT="8080" syntax rather than inline PORT=8080.
• Solution: Used curl.exe directly to verify raw JSON payloads and HTTP status codes cleanly, and verified environment-driven port binding using PowerShell's $env:PORT syntax before resetting it.

6. GitHub Community

I starred the main inno-devops-labs/DevOps-Core-Course repository as well as the simple-container-com/api open-source container deployment project to follow their updates. I also followed the course instructor (@Cre-eD) and teaching assistants (@Naghme98, @pierrepicaud) on GitHub to stay connected with the course community.

---
