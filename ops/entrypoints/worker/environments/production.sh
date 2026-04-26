#!/bin/sh

CPU_CORES=$(nproc)
MAX_WORKERS=$((CPU_CORES * 2 + 1))
MIN_WORKERS=$((CPU_CORES / 2))
if [ "$MIN_WORKERS" -lt 2 ]; then
  MIN_WORKERS=1
fi


echo "WORKER | PRODUCTION | AUTOSCALE: ${MAX_WORKERS},${MIN_WORKERS}"
celery -A app_worker.worker_app worker \
    --autoscale=${MAX_WORKERS},${MIN_WORKERS} \
    --loglevel=INFO \
    --events \
    --task-events \
    --hostname=worker1@%h \
    -Q high_prio_fast,high_prio_slow,mid_prio_fast,mid_prio_slow,low_prio_fast,low_prio_slow
