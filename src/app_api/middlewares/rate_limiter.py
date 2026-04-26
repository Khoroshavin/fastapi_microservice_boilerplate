from collections.abc import Awaitable, Callable

from typing import Optional

from fastapi import Response, Request
from fastapi.responses import JSONResponse
from fastapi_babel import _

from starlette.middleware.base import BaseHTTPMiddleware

from loguru import logger
from core.settings import rate_limiter_settings
from core.cache import Cache


class RateLimiterMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        self.service: str = 'RateLimiterMiddleware'
        self.RATE_LIMIT: int = rate_limiter_settings.RATE_LIMITER_LIMIT
        self.TIME_WINDOW: int = rate_limiter_settings.RATE_LIMITER_TIME_WINDOW
        super().__init__(app)

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        o: str = f'{self.service} dispatch'

        ip: str = request.client.host

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.rate_limiter}_{ip}'

        limit: Optional[int] = int(await cache.get(cache_key))
        logger.debug(f'{o} limit: {limit}, ip: {ip}')

        if not limit:
            await cache.set(cache_key, str(1), self.TIME_WINDOW)
            return await call_next(request)

        elif limit and limit >= self.RATE_LIMIT:
            return JSONResponse(
                status_code=429,
                content={'detail': _('Too Many Requests')},
            )

        else:
            await cache.incr(cache_key)
            await cache.update_expiration(cache_key, self.TIME_WINDOW)

            return await call_next(request)
