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

# Create an isolated virtual environment for clean transfer to runtime stage
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements first to maximize Docker layer cache hits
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

# Create numeric non-root user and group (UID/GID 10001)
RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 --gid 10001 --shell /usr/sbin/nologin --create-home appuser

# Copy only the pre-built virtual environment from builder stage
COPY --from=builder --chown=10001:10001 /opt/venv /opt/venv

# Copy application source code with non-root ownership
COPY --chown=10001:10001 app.py .

# Switch to numeric UID for Kubernetes runAsNonRoot compatibility
USER 10001

EXPOSE 5000

# Python-based healthcheck (slim image does not include curl or wget)
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0', timeout=2)" || exit 1

# Exec-form CMD so PID 1 receives SIGTERM directly
CMD ["python", "app.py"]
