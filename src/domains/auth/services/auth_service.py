from typing import Optional

from domains.auth import enums as auth_enums
from domains.auth.dto import auth_dto
from domains.auth.exceptions.auth_exceptions import AuthException

from domains.users.services.user_auth_service import UserAuthService


class AuthApiService:
    def __init__(self):
        self.service: str = 'AuthApiService'
        self.allowed_access_roles: list = [
            auth_enums.AccessRoleEnum.USER,
        ]
        self.allowed_refresh_roles: list = [
            auth_enums.AccessRoleEnum.USER,
        ]

    async def access(
        self,
        method: auth_enums.AuthMethodEnum,
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.AccessRequestDTO,
    ) -> Optional[auth_dto.AccessResponseDTO]:
        """
        Access auth wrapper to handle different roles.
        """

        if role not in self.allowed_access_roles:
            raise AuthException.role_not_allowed()

        if role == auth_enums.AccessRoleEnum.USER:
            return await UserAuthService().access(method, role, payload)
        else:
            raise AuthException.role_not_allowed()

    async def refresh(
        self,
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.RefreshRequestDTO,
    ) -> Optional[auth_dto.AccessResponseDTO]:
        """
        Refresh auth wrapper to handle different roles.
        """

        if role not in self.allowed_refresh_roles:
            raise AuthException.role_not_allowed()

        if role == auth_enums.AccessRoleEnum.USER:
            return await UserAuthService().refresh(role, payload)
        else:
            raise AuthException.role_not_allowed()
