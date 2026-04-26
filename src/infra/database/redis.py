from typing import Any, Optional

from loguru import logger
import redis.asyncio as async_redis

from core.settings import redis_settings


def handle_except(func):
    async def wrapper(*args, **kwargs) -> Any:
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            logger.error(f'ERROR: {e} | args: {args} | kwargs: {kwargs}')
            return None

    return wrapper


class Redis:
    _instance: Optional['Redis'] = None
    _pool: Optional[async_redis.ConnectionPool] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._pool is not None:
            return

        self.service: str = 'Redis'
        self.client: Optional[async_redis.Redis] = None

        if not self._pool:
            self._pool = async_redis.ConnectionPool.from_url(
                redis_settings.DSN,
                encoding='utf-8',
                decode_responses=True,
            )

        if not self.client:
            self.client = async_redis.Redis(connection_pool=self._pool)
            logger.debug(f'{self.service} connection pool established')

    async def shutdown(self) -> None:
        """Close the Redis connection pool and reset the instance."""

        if self._pool is None:
            return

        try:
            await self._pool.disconnect()
            logger.info(f'{self.service} connection pool closed')
        except Exception as e:
            logger.warning(f'Failed to close redis pool | ERROR: {e}')
        finally:
            self._pool = None
            self.client = None
            Redis._instance = None

    @handle_except
    async def delete_by_pattern(self, pattern: str) -> bool:
        """Delete keys by pattern"""
        cursor = b'0'
        deleted_count = 0
        while cursor:
            cursor, keys = self.client.scan(cursor, match=pattern, count=100)
            if keys:
                deleted_count += self.client.delete(*keys)
        return bool(deleted_count)
