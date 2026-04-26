from fastapi import APIRouter
from fastapi.responses import Response

from domains.technical.health import Health


class HealthCheckRouter:
    r: APIRouter = APIRouter(
        tags=['technical'],
    )

    @staticmethod
    @r.get(
        '/healthcheck/',
        summary='Health Check',
        responses={
            200: {
                'description': 'Service is healthy',
                'content': {'application/json': {'example': {'redis': True}}},
            },
            503: {
                'description': 'Service is unhealthy',
                'content': {'application/json': {'example': {'redis': False}}},
            },
        },
    )
    async def health_check() -> Response:
        is_health: bool = await Health().check()

        return Response(status_code=200 if is_health else 503)
