#!/bin/sh

echo "ADMIN | PRODUCTION"

LOG_CONFIG=core/configs/logging_prod.json

python app_admin/manage.py migrate --noinput
python app_admin/manage.py collectstatic --no-input --clear
python app_admin/manage.py createsuperuser --noinput

#uvicorn app_admin.asgi:application --workers 1 --host 0.0.0.0 --port 8001
gunicorn --bind 0.0.0.0:8001 --workers 1 --threads 1 --timeout 60 app_admin.wsgi:application --log-config-json=$LOG_CONFIG
