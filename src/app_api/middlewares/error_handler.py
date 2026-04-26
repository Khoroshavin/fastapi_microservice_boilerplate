import traceback

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi_babel import _

from starlette.middleware.base import BaseHTTPMiddleware

from loguru import logger


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.name: str = 'ErrorHandlerMiddleware'

    async def __custom_raise(self) -> JSONResponse:
        return JSONResponse(status_code=418, content={'detail': _('Unexpected error. Please try later.')})

    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            if 500 <= response.status_code < 600:
                logger.warning(
                    f'Request url: {request.url} response status: {response.status_code} | response: {response}'
                )
                return await self.__custom_raise()
            return response
        except Exception as e:
            logger.error(
                f'Unhandled Exception , Request to {request.url}, Error {e}, traceback: {traceback.format_exc()}'
            )
            return await self.__custom_raise()
