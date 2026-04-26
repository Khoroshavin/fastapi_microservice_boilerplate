import asyncio
from typing import Optional, Any

from kombu import Queue
from celery import Celery, signals

from core.settings import worker_settings
from core.orm.session_factory import SessionFactory

from domains.communications.emailing.services.email_account_service import EmailAccountService
from domains.communications.sms.services.sms_account_service import SmsAccountService
from domains.technical.health import Health

from app_worker.queues import QueueName

worker_app: Celery = Celery('worker', **worker_settings.model_dump())

worker_app.conf.task_queues = (
    Queue(QueueName.high_prio_fast),
    Queue(QueueName.high_prio_slow),
    Queue(QueueName.mid_prio_fast),
    Queue(QueueName.mid_prio_slow),
    Queue(QueueName.low_prio_fast),
    Queue(QueueName.low_prio_slow),
)

worker_app.conf.task_routes = {
    'send_verification_email': {'queue': QueueName.mid_prio_slow},
}

_event_loop: Optional[asyncio.AbstractEventLoop] = None


@signals.worker_process_init.connect
def init_worker(**kwargs):
    global _event_loop
    _event_loop = asyncio.new_event_loop()
    asyncio.set_event_loop(_event_loop)
    SessionFactory()


@signals.worker_process_shutdown.connect
def shutdown_worker(**kwargs):
    global _event_loop
    if _event_loop and _event_loop.is_running():
        _event_loop.run_until_complete(SessionFactory().shutdown())
    if _event_loop:
        _event_loop.close()


def run_async(coro: Any) -> Any:
    global _event_loop
    if _event_loop is None:
        _event_loop = asyncio.new_event_loop()
        asyncio.set_event_loop(_event_loop)
        SessionFactory()
    return _event_loop.run_until_complete(coro)


@worker_app.task(
    name='send_verification_email',
)
def send_verification_email(user_uid: str, locale: Optional[str] = 'en') -> Any:
    return run_async(EmailAccountService().verify_email(user_uid, locale))


@worker_app.task(
    name='send_forgot_password_email',
    queue=QueueName.mid_prio_slow,
)
def send_forgot_password_email(user_uid: str, locale: Optional[str] = 'en') -> Any:
    return run_async(EmailAccountService().forgot_password(user_uid, locale))


@worker_app.task(
    name='send_verification_sms',
    queue=QueueName.mid_prio_slow,
)
def send_verification_sms(user_uid: str, locale: Optional[str] = 'en') -> Any:
    return run_async(SmsAccountService().verify_phone(user_uid, locale))


@worker_app.task(
    name='healthcheck_minute',
    queue=QueueName.mid_prio_fast,
)
def healthcheck_minute() -> Any:
    return run_async(Health().check())


@worker_app.task(
    name='healthcheck_midnight',
    queue=QueueName.mid_prio_fast,
)
def healthcheck_midnight() -> Any:
    return run_async(Health().check())
