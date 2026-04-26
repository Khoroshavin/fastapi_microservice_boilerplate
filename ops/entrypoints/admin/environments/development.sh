#!/bin/sh

echo "ADMIN | DEVELOPMENT"

LOG_CONFIG=core/configs/logging_dev.json

python app_admin/manage.py migrate --noinput
python app_admin/manage.py collectstatic --no-input --clear
python app_admin/manage.py createsuperuser --noinput

python app_admin/manage.py runserver 0.0.0.0:8001

#uvicorn app_admin.asgi:application --workers 1 --host 0.0.0.0 --port 8001 --reload
#gunicorn --bind 0.0.0.0:8001 --workers 1 --threads 1 --timeout 60 app_admin.wsgi:application --log-config-json=$LOG_CONFIG

