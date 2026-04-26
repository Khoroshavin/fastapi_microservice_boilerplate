FROM python:3.13.12-slim-trixie
LABEL AUTHOR="example.com"
LABEL MAINTAINER="example.com"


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
        gettext \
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
    --group app_admin

COPY /ops/entrypoints/admin /ops/entrypoints/admin
RUN chmod +x -R /ops/entrypoints/

COPY ../src/app_admin /app/app_admin
COPY ../src/core/settings.py /app/core/settings.py
COPY ../src/core/configs/logging_dev.json /app/core/configs/logging_dev.json
COPY ../src/core/configs/logging_prod.json /app/core/configs/logging_prod.json

EXPOSE 8001

HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=5 \
    CMD curl -f http://localhost:8001/healthcheck/

ENTRYPOINT ["sh", "-c", "sh ../ops/entrypoints/admin/entry.sh"]
