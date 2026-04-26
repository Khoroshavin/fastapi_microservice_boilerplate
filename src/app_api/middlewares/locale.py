from fastapi import Request

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.datastructures import Headers, MutableHeaders


class LocaleMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        allowed_langs: list = ['cs', 'en', 'ru']

        if not request.headers:
            request.headers: Headers = Headers()
            request.scope['headers'].append((b'accept-language', b'cs'))
            return await call_next(request)

        if not request.headers.get('accept-language'):
            request.scope['headers'].append((b'accept-language', b'cs'))
            return await call_next(request)

        if request.headers and request.headers.get('accept-language'):
            accept_langs = request.headers.get('accept-language')

            for item in allowed_langs:
                if item in accept_langs:
                    return await call_next(request)

            row_headers = MutableHeaders(request.headers)
            row_headers['accept-language'] = 'cs'
            request._headers = row_headers
            request.scope.update(headers=request.headers.raw)

        return await call_next(request)
