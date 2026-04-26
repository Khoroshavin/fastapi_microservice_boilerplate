from sentry_sdk.integrations.starlette import StarletteIntegration
from sentry_sdk.integrations.fastapi import FastApiIntegration

from core.settings import settings


def sentry_config() -> dict:
    return {
        'dsn': settings.SENTRY_DSN,
        'environment': settings.ENVIRONMENT,
        'release': str(settings.ENVIRONMENT + ' ' + settings.APP_VERSION),
        'server_name': str(settings.ENVIRONMENT + ' ' + settings.APP_VERSION),
        'traces_sample_rate': True,
        'attach_stacktrace': True,
        'integrations': [
            StarletteIntegration(transaction_style='endpoint'),
            FastApiIntegration(transaction_style='endpoint'),
        ],
    }
