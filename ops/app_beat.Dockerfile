FROM python:3.13.12-slim-trixie
LABEL AUTHOR="example.com"
LABEL MAINTAINER="example.com"

#RUN groupadd --system --gid 999 nonroot \
# && useradd --system --gid 999 --uid 999 --create-home nonroot

ENV PYTHONFAULTHANDLER=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    UV_PROJECT_ENVIRONMENT="/usr/local/" \
    UV_CACHE_DIR=/root/.cache/uv \
    UV_COMPILE_BYTECODE=1 \
    UV_PYTHON=python3.13.12


RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        curl  \
        ghostscript \
    && rm -rf /var/lib/apt/lists/*


COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
COPY pyproject.toml uv.lock ./app/

WORKDIR /app

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync \
    --frozen \
    --no-install-project \
    --group app_beat

COPY /ops/entrypoints/beat /ops/entrypoints/beat
RUN chmod +x -R /ops/entrypoints/

COPY ../src/core/settings.py /app/core/settings.py
COPY ../src/app_worker/beat_app.py /app/app_worker/beat_app.py
COPY ../src/app_worker/queues.py /app/app_worker/queues.py

HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD celery -A app_worker.beat_app status

ENTRYPOINT ["sh", "-c", "sh ../ops/entrypoints/beat/entry.sh"]
