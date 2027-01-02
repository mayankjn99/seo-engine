FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PORT=8000

WORKDIR /app

COPY pyproject.toml README.md LICENSE NOTICE MANIFEST.in ./
COPY seo_engine ./seo_engine
COPY jevseo ./jevseo
COPY licenses/jev-seo-MIT.txt licenses/claude-seo-MIT.txt ./licenses/

RUN pip install --no-cache-dir ".[server]" \
    && useradd --create-home --uid 10001 appuser

USER appuser

EXPOSE 8000

CMD ["seo-engine-server"]
