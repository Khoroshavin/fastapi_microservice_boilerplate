from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from fastapi_babel.middleware import BabelMiddleware

from core.settings import settings
from core.settings import rate_limiter_settings
from core.configs.babel import babel_config

from app_api.middlewares.locale import LocaleMiddleware
from app_api.middlewares.log_request import LogRequestsMiddleware
from app_api.middlewares.error_handler import ErrorHandlerMiddleware
from app_api.middlewares.rate_limiter import RateLimiterMiddleware


class MiddlewareManager:
    @staticmethod
    def add(app: FastAPI) -> None:
        if rate_limiter_settings.RATE_LIMITER_IS_ACTIVE:
            app.add_middleware(RateLimiterMiddleware)

        app.add_middleware(GZipMiddleware, minimum_size=1000)

        if not settings.IS_DEVELOPMENT:
            app.add_middleware(ErrorHandlerMiddleware)

        app.add_middleware(BabelMiddleware, babel_configs=babel_config)
        app.add_middleware(LogRequestsMiddleware)
        app.add_middleware(LocaleMiddleware)

        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.CORS_ORIGINS.split(','),
            allow_credentials=True,
            allow_methods=['*'],
            allow_headers=['*'],
        )
