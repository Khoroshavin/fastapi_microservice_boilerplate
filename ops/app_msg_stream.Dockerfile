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
    --group app_api \
    --group app_msg_stream

COPY /ops/entrypoints/msg_stream /ops/entrypoints/msg_stream
RUN chmod +x -R /ops/entrypoints/

COPY ../src /app

RUN rm -rf /app/app_admin \
    rm -rf /app/tests \
    rm -rf /app/static

EXPOSE 8000

#HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=5 \
#    CMD curl -f http://localhost:8000/healthcheck/

ENTRYPOINT ["sh", "-c", "sh ../ops/entrypoints/msg_stream/entry.sh"]
