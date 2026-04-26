from typing import Optional, Any

from core.orm.base_repo import BaseRepo


class UserRepo(BaseRepo):
    @classmethod
    async def get_email_verified(cls, **kwargs) -> Optional[Any]:
        """
        Get User with verified email
        """
        return await cls.first(is_email_verified=True, **kwargs)

    @classmethod
    async def get_phone_verified(cls, **kwargs) -> Optional[Any]:
        """
        Get User with verified phone
        """
        return await cls.first(is_phone_verified=True, **kwargs)
