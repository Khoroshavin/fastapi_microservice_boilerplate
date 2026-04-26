from typing import Annotated, Optional

from fastapi import Depends, Request
from fastapi.security import HTTPBearer

from loguru import logger

from core.exceptions.common_exception import CommonException

from domains.auth.enums import AccessRoleEnum
from domains.users.models import user_models

from modules.security.tokens.jwt import JWT

token_auth_scheme: HTTPBearer = HTTPBearer()


class UserGuards:
    @staticmethod
    async def auth(token: Annotated[HTTPBearer, Depends(token_auth_scheme)]) -> Optional[user_models.User]:
        if not token or not token.credentials:
            raise CommonException.unauthorized()

        uid: str = JWT().decode_token(token.credentials, AccessRoleEnum.USER.value)

        user: Optional[user_models.User] = await user_models.User.first(uid=uid)
        logger.debug(f'User: {user}')

        if not user:
            raise CommonException.unauthorized()

        return user

    @staticmethod
    async def auth_optional(request: Request) -> user_models.User | None:
        auth_token: Optional[str] = request.headers.get('Authorization', None)
        uid: Optional[str] = None

        if auth_token:
            uid: str = JWT().decode_token(auth_token.replace('Bearer ', ''), AccessRoleEnum.USER.value)

        user: Optional[user_models.User] = await user_models.User.first(uid=uid)
        if not user:
            return None

        return user
