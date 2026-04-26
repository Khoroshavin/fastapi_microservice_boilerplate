import time

from typing import Any

from fastapi import Response, Request

from starlette.middleware.base import BaseHTTPMiddleware

from loguru import logger


# class LogRequestsMiddleware(BaseHTTPMiddleware):
#     def __init__(self, app: FastAPI) -> None:
#         super().__init__(app)
#
#     async def dispatch(self, request: Request, call_next) -> Response:
#         start_time = time.time()
#
#         response: Response = await call_next(request)
#         if request.url and '/api/' in str(request.url):
#             duration = time.time() - start_time
#
#             if duration >= 1:
#                 duration = f'{duration:.2f} s'
#             elif duration >= 0.001:
#                 duration = f'{duration * 1000:.2f} ms'
#             else:
#                 duration = f'{duration * 1_000_000:.0f} ns'
#
#             request_data: dict = {
#                 'duration': duration,
#                 'method': request.method if request.method else 'no method in request',
#                 'url': str(request.url) if request.url else 'no url in request',
#                 'query_params': dict(request.query_params),
#                 'status_code': response.status_code,
#                 'process_time': duration,
#                 'user_agent': request.headers.get('user-agent', 'unknown'),
#                 'client_ip': request.client.host if request.client else 'unknown',
#                 'x_forwarded_for': request.headers.get('x-forwarded-for', 'unknown'),
#                 'x_real_ip': request.headers.get('x-real-ip', 'unknown'),
#             }
#             logger.debug(f'REQUEST: {request_data}')
#
#         return response


class LogRequestsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        if '/api/' not in str(request.url):
            return await call_next(request)

        start_time = time.time()

        body = await request.body()

        async def receive() -> dict[str, Any]:
            return {'type': 'http.request', 'body': body, 'more_body': False}

        request._receive = receive

        try:
            response = await call_next(request)
        except Exception as e:
            logger.error(f'Request failed: {e}')
            raise e

        process_time = time.time() - start_time
        duration = self._format_duration(process_time)

        try:
            payload = await request.json() if body else None
        except Exception:
            payload = 'could not parse json'

        request_data = {
            'duration': duration,
            'method': request.method,
            'url': str(request.url),
            'query_params': dict(request.query_params),
            'status_code': response.status_code,
            'user_agent': request.headers.get('user-agent', 'unknown'),
            'client_ip': request.client.host if request.client else 'unknown',
            'payload': payload,
        }

        logger.debug(f'REQUEST: {request_data}')
        return response

    def _format_duration(self, duration: float) -> str:
        if duration >= 1:
            return f'{duration:.2f} s'
        if duration >= 0.001:
            return f'{duration * 1000:.2f} ms'
        return f'{duration * 1_000_000:.0f} ns'
