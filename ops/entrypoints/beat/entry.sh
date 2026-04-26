#!/bin/sh

echo "BEAT"
celery -A app_worker.beat_app beat --loglevel=DEBUG
