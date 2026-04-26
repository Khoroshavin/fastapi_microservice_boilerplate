#!/bin/sh

MIN_WORKERS=1
MAX_WORKERS=1

echo "WORKER | DEVELOPMENT | AUTOSCALE: ${MAX_WORKERS},${MIN_WORKERS}"
celery -A app_worker.worker_app worker \
  --autoscale=${MAX_WORKERS},${MIN_WORKERS} \
  --loglevel=DEBUG \
  --pool=prefork \
  --task-events \
  --events \
  --hostname=worker@${HOSTNAME} \
  -Q high_prio_fast,high_prio_slow,mid_prio_fast,mid_prio_slow,low_prio_fast,low_prio_slow

