#!/bin/sh

CPU=$(nproc)
#W=$((CPU * 2 + 1))
W=1
LOG_CONFIG=core/configs/logging_dev.json

echo "WORKERS: $W"
echo "LOG CONFIG: $LOG_CONFIG"
echo "API | DEVELOPMENT | WORKERS: $W | LOG CONFIG: $LOG_CONFIG"

fastapi dev \
  app_api/app.py \
  --host=0.0.0.0 \
  --port=8000 \


#uvicorn app_api.app:app --workers $W --host 0.0.0.0 --port 8000 --reload --log-config=$LOG_CONFIG --no-server-header
