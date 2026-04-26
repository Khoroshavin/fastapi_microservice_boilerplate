#!/bin/sh

CPU=$(nproc)
#W=$((CPU * 2 + 1))
W=$CPU
LOG_CONFIG=core/configs/logging_prod.json

echo "WORKERS: $W"
echo "LOG CONFIG: $LOG_CONFIG"
echo "API | PRODUCTION | WORKERS: $W | LOG CONFIG: $LOG_CONFIG"

gunicorn app_api.app:app \
  --workers "$W" \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 600 \
  --log-config-json=$LOG_CONFIG

