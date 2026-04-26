from datetime import timedelta

from celery import Celery
from celery.schedules import crontab

from core.settings import worker_settings

from app_worker.queues import QueueName

beat_app: Celery = Celery('beat')
config = worker_settings.model_dump()
beat_app.conf.update(**config)


beat_app.conf.beat_schedule = {
    'healthcheck_minute': {
        'task': 'healthcheck_minute',
        # 'schedule': crontab(minute='*'),
        'schedule': timedelta(minutes=1),
        'options': {
            'queue': QueueName.mid_prio_fast,
        },
    },
    'healthcheck_midnight': {
        'task': 'healthcheck_midnight',
        'schedule': crontab(hour=0, minute=0),
        'options': {
            'queue': QueueName.mid_prio_fast,
        },
    },
}
