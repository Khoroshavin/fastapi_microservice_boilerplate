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
    --group app_worker

COPY /ops/entrypoints/worker /ops/entrypoints/worker
RUN chmod +x -R /ops/entrypoints/

COPY ../src/core /app/core
COPY ../src/domains /app/domains
COPY ../src/app_worker /app/app_worker
COPY ../src/modules /app/modules
COPY ../src/infra /app/infra
COPY ../src/app_api/i18n /app/app_api/i18n


HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD celery -A app_worker.worker_app status

ENTRYPOINT ["sh", "-c", "sh ../ops/entrypoints/worker/entry.sh"]
