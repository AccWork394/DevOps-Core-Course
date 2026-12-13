# Lab 2 — Docker Containerization Report

## 1. Dockerfile & `.dockerignore` Design

### `app_python/Dockerfile`

```dockerfile
# syntax=docker/dockerfile:1

# ==========================================
# Stage 1: Builder (installs dependencies)
# ==========================================
FROM python:3.13.2-slim-bookworm AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /build

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ==========================================
# Stage 2: Runtime (minimal, non-root)
# ==========================================
FROM python:3.13.2-slim-bookworm AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    HOST=0.0.0.0 \
    PORT=5000

WORKDIR /app

RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 --gid 10001 --shell /usr/sbin/nologin --create-home appuser

COPY --from=builder --chown=10001:10001 /opt/venv /opt/venv
COPY --chown=10001:10001 app.py .

USER 10001

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0', timeout=2)" || exit 1

CMD ["python", "app.py"]

app_python/.dockerignore

dockerignore
.git
.gitignore
venv/
.venv/
__pycache__/
*.py[cod]
*$py.class
.pytest_cache/
.ruff_cache/
.coverage
htmlcov/
tests/
docs/
*.md
.env
.env.*
*.pem
*.key
.vscode/
.idea/
*.swp
.DS_Store
Thumbs.db

Line-by-Line Engineering Justifications

• FROM python:3.13.2-slim-bookworm: Pins an exact patch version on Debian Bookworm slim to avoid :latest drift while eliminating ~1 GB of compilers and headers present in the full Python image.
• WORKDIR /app: Establishes a dedicated, predictable working directory instead of polluting / or relying on root home paths.
• RUN groupadd --gid 10001 ... && useradd --uid 10001 ...: Creates an unprivileged user with a high numeric UID (>= 10000) to prevent host root escalation on container breakout and satisfy Kubernetes runAsNonRoot: true policies.
• COPY requirements.txt . before COPY app.py .: Separates slow dependency installation into an earlier cached layer so code edits rebuild in under one second without re-downloading packages.
• --no-cache-dir: Prevents pip from writing wheel archives to ~/.cache/pip, keeping intermediate and final image layers free of dead weight.
• USER 10001: Enforces non-root execution by default using a numeric UID that container runtimes can validate without parsing /etc/passwd.
• EXPOSE 5000: Documents the container's listening TCP port (5000) for operators and orchestrators.
• HEALTHCHECK using Python urllib.request: Probes /health using Python's standard library because python:3.13-slim intentionally excludes curl and wget to minimize attack surface.
• CMD ["python", "app.py"] (exec form): Runs Python directly as PID 1 instead of wrapping it in /bin/sh -c, ensuring SIGTERM signals reach the application cleanly during container shutdowns.

2. Build, Run & Non-Root Verification

$ docker build -t devops-info-service:1.0.0 ./app_python
=> exporting manifest list sha256:9aecbd569ba35f9739f7c50678fba107da3c065d4f34d9133abbdc888ae7c886
=> naming to docker.io/library/devops-info-service:1.0.0

$ docker run -d --name info-test -p 5000:5000 devops-info-service:1.0.0
46dde1d04ffefbf2fec964b71781672dc7621c361960602e69c98daace24a35d

$ docker exec info-test id
uid=10001(appuser) gid=10001(appgroup) groups=10001(appgroup)

$ curl.exe -s http://localhost:5000/
{"endpoints":[{"description":"Service, system, runtime, and request metadata","method":"GET","path":"/"},{"description":"Health check probe endpoint","method":"GET","path":"/health"}],"request":{"client_ip":"172.17.0.1","method":"GET","path":"/","user_agent":"curl/8.23.0"},"runtime":{"current_time":"2026-12-13T09:31:04.395182+00:00","timezone":"UTC","uptime_human":"3 seconds","uptime_seconds":3},"service":{"description":"DevOps Info Service reporting runtime and host metadata","framework":"Flask","name":"devops-info-service","version":"1.0.0"},"system":{"architecture":"x86_64","cpu_count":12,"hostname":"46dde1d04ffe","platform":"Linux","platform_version":"#1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026","python_version":"3.13.2"}}

$ curl.exe -s http://localhost:5000/health
{"status":"healthy","timestamp":"2026-12-13T09:31:04.509767+00:00","uptime_seconds":3}

3. Multi-Stage Build & Size Comparison


Build Variant	Image Tag	Disk Usage	Compressed Content Size
Single-Stage
	devops-info-service:single-stage	202 MB	49.4 MB
Multi-Stage
	devops-info-service:1.0.0	206 MB	49.9 MB

Honest Architectural Analysis:
For a pure-Python application like Flask (which installs pre-built pure-Python wheels without compiling C extensions via gcc), a multi-stage build does not shrink the final image size. In fact, copying the isolated /opt/venv directory from builder into runtime adds roughly 4 MB (0.5 MB compressed) of virtual environment metadata overhead. However, multi-stage builds remain valuable in production because they enforce strict separation between build-time tooling and the immutable runtime environment—a pattern that yields dramatic size reductions (often >90%) for compiled languages such as Go or C-extension Python builds.

4. Trivy Security Vulnerability Analysis


Scan Results

text
# Full scan
$ docker run --rm -v //var/run/docker.sock:/var/run/docker.sock aquasec/trivy:0.69.3 image --db-repository public.ecr.aws/aquasecurity/trivy-db:2 devops-info-service:1.0.0
Detected OS: debian 12.10 (97 OS packages)
Python packages scanned: 1 (0 application-level vulnerabilities)

# Gated CI scan (--severity HIGH,CRITICAL --exit-code 1)
$ docker run --rm -v //var/run/docker.sock:/var/run/docker.sock aquasec/trivy:0.69.3 image --db-repository public.ecr.aws/aquasecurity/trivy-db:2 --severity HIGH,CRITICAL --exit-code 1 devops-info-service:1.0.0
Total: 74 (HIGH: 65, CRITICAL: 9)
Exit code: 1

Finding Deep-Dive & Remediation

• Finding: CVE-2023-45853 (CRITICAL, CVSS 9.8) in OS package zlib1g (1:1.2.13.dfsg-1, status: will_not_fix in Debian 12).
• Explanation: An integer overflow in MiniZip's zipOpenNewFileInZip4_64 function within zlib can lead to a heap-based buffer overflow when processing crafted archive filenames or extra fields.
• Remediation & Risk Assessment: Our Python Flask service does not invoke MiniZip archive creation functions, so exploitability in our runtime path is minimal. Furthermore, python-pkg dependencies (Flask==3.1.3 and transitive libraries) reported 0 vulnerabilities. To eliminate upstream Debian OS-level CVEs in future iterations, we can upgrade to newer Debian point-release base tags as patches land or migrate to hardened/distroless base images (e.g., Chainguard or Google Distroless) that strip unnecessary OS utilities. No findings were suppressed via .trivyignore.

5. Container Registry Publication

• Public Registry URL: ghcr.io/accwork394/devops-info-service:1.0.0 (also tagged :latest)
• Image Digest: sha256:9aecbd569ba35f9739f7c50678fba107da3c065d4f34d9133abbdc888ae7c886
text
\$ docker push ghcr.io/accwork394/devops-info-service:1.0.0
1.0.0: digest: sha256:9aecbd569ba35f9739f7c50678fba107da3c065d4f34d9133abbdc888ae7c886 size: 856

\$ docker rmi ghcr.io/accwork394/devops-info-service:1.0.0
\$ docker pull ghcr.io/accwork394/devops-info-service:1.0.0
Status: Downloaded newer image for ghcr.io/accwork394/devops-info-service:1.0.0