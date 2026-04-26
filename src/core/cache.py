import json
from typing import Optional

from enum import Enum

from core.settings import settings
from infra.database.redis import Redis


class Expiration(int, Enum):
    """Cache expiration in seconds"""

    minutes_1 = 60
    minutes_5 = 300 if not settings.IS_DEBUG else 60
    minutes_10 = 600 if not settings.IS_DEBUG else 60
    hours_1 = 3600 if not settings.IS_DEBUG else 60
    days_1 = 216000 if not settings.IS_DEBUG else 60
    days_7 = 1512000 if not settings.IS_DEBUG else 60


class Keys(str, Enum):
    """Cache keys"""

    user_detail = 'user_detail'
    verify_code_email = 'verify_code_email'
    verify_code_phone = 'verify_code_phone'
    forgot_password_email = 'forgot_password_email'
    forgot_password_phone = 'forgot_password_phone'
    rate_limiter = 'rate_limiter'


class Cache:
    """
    Cache class to handle caching operations
    """

    def __init__(self):
        self.keys: type[Keys] = Keys
        self.expiration: type[Expiration] = Expiration
        self.provider: Redis = Redis()

    def loads(self, cache: str) -> dict:
        return json.loads(cache)

    def dumps(self, cache: dict) -> str:
        return json.dumps(cache, default=str)

    async def set(self, key: str, value: str, expiration: Optional[int] = Expiration.hours_1.value) -> bool:
        """Set value to a cache"""
        return await self.provider.client.set(key, value, expiration)

    async def get(self, key: str) -> Optional[str]:
        """Get value from a cache"""
        return await self.provider.client.get(key)

    async def delete(self, key: str) -> bool:
        """Delete a key from the cache"""
        return await self.provider.client.delete(key)

    async def is_exist(self, key: str) -> bool:
        """Check if a key exists in the cache"""
        return bool(await self.provider.client.exists(key))

    async def delete_by_pattern(self, pattern: str) -> bool:
        """Delete keys by pattern"""
        return await self.provider.delete_by_pattern(pattern)

    async def update_expiration(self, key: str, expiration: Optional[int] = Expiration.hours_1.value) -> None:
        """Update a key's expiration time"""
        await self.provider.client.expire(key, expiration)

    async def incr(self, key: str) -> int:
        """Increment a key's value"""
        return await self.provider.client.incr(key)
