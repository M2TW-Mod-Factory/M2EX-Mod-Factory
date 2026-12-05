# Lightweight multi-arch (`linux/amd64`, `linux/arm64`) Core Web/API image.
# Heavy optional dependencies (pywebview, 3D mesh decimation, offline TTS) live in
# `requirements-extras.txt` and are intentionally excluded from this core image.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    M2EX_DEV_ROOT=/data \
    M2EX_RUNTIME_DB=/data/runtime/runtime.db

WORKDIR /app

# Core web + image runtime dependencies (no GUI/pywebview/ML extras)
RUN pip install --no-cache-dir \
    "fastapi>=0.115.0" \
    "uvicorn[standard]>=0.30.0" \
    "pydantic>=2.0.0" \
    "Pillow>=10.0.0"

COPY pyproject.toml README.md LICENSE COPYRIGHT_AND_ASSETS*.md ./
COPY packages/ ./packages/
COPY orchestrator/ ./orchestrator/
COPY shells/ ./shells/
COPY profiles/ ./profiles/
COPY schema/ ./schema/
COPY scripts/ ./scripts/

RUN pip install --no-cache-dir --no-deps -e .

RUN useradd --create-home --shell /bin/bash m2ex \
    && mkdir -p /data/m2ex-data-vault /data/asset-vault /data/projects /data/inbox /data/runtime \
    && chown -R m2ex:m2ex /app /data

USER m2ex

EXPOSE 8765

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/api/health', timeout=3)"

CMD ["uvicorn", "shells.web.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8765", "--proxy-headers", "--forwarded-allow-ips=*"]
