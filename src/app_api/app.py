import sentry_sdk
from contextlib import asynccontextmanager

from fastapi import FastAPI

from fastapi_babel import Babel
from prometheus_fastapi_instrumentator import Instrumentator

from core.configs.babel import babel_config
from core.configs.app import app_config
from core.configs.sentry import sentry_config
from core.orm.session_factory import SessionFactory

from app_api.middlewares.middleware_manager import MiddlewareManager
from infra.database.redis import Redis

from domains.technical.routers.health import HealthCheckRouter
from app_api.transport.rest.v1_routers import rest_v1_routers
from app_api.transport.msg_streaming.v1_routers import streaming_v1_routers


sentry_sdk.init(**sentry_config())


@asynccontextmanager
async def lifespan(app: FastAPI):
    session_factory: SessionFactory = SessionFactory()
    redis: Redis = Redis()

    yield

    await redis.shutdown()
    await session_factory.shutdown()


app: FastAPI = FastAPI(
    lifespan=lifespan,
    **app_config(),
)

MiddlewareManager.add(app)

app.include_router(HealthCheckRouter.r)

for router in rest_v1_routers if rest_v1_routers else []:
    app.include_router(router, prefix='/api/v1')

for router in streaming_v1_routers if streaming_v1_routers else []:
    app.include_router(router)


Instrumentator().instrument(app).expose(app)


if __name__ == '__main__':
    Babel(babel_config).run_cli()
