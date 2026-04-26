from typing import Optional

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine, async_sessionmaker

from core.settings import postgres_settings


class SessionFactory:
    _instance: 'SessionFactory' = None
    _engine: Optional[AsyncEngine] = None
    _session_maker: Optional[async_sessionmaker[AsyncSession]] = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not self._engine:
            self._engine = create_async_engine(
                postgres_settings.DSN_ASYNC,
                echo=False,
                pool_size=postgres_settings.POOL_SIZE,
                max_overflow=postgres_settings.MAX_OVERFLOW,
            )

        if not self._session_maker:
            self._session_maker = async_sessionmaker(
                bind=self._engine,
                expire_on_commit=False,
                class_=AsyncSession,
            )

    async def shutdown(self) -> None:
        if self._engine:
            await self._engine.dispose()

    def get_session(self) -> AsyncSession:
        if not self._session_maker:
            raise RuntimeError('Database is not initialized')
        return self._session_maker()
