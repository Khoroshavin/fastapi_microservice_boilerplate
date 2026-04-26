from app_worker.worker_app import worker_app


async def send_verification_email(kwargs: dict) -> None:
    worker_app.send_task(
        'send_verification_email',
        kwargs=kwargs,
    )


async def send_forgot_password_email(kwargs: dict) -> None:
    worker_app.send_task(
        'send_forgot_password_email',
        kwargs=kwargs,
    )


async def send_verification_sms(kwargs: dict) -> None:
    worker_app.send_task(
        'send_verification_sms',
        kwargs=kwargs,
    )
