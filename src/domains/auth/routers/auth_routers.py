from fastapi import APIRouter

from domains.auth import enums as auth_enums
from domains.auth.dto import auth_dto

from domains.auth.services.auth_service import AuthApiService


class AuthRouter:
    r: APIRouter = APIRouter(
        prefix='/auth',
        tags=['auth v1'],
    )

    @staticmethod
    @r.post(
        '/access/{method}/{role}/',
        response_model=auth_dto.AccessResponseDTO,
        status_code=200,
    )
    async def access(
        method: auth_enums.AuthMethodEnum,
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.AccessRequestDTO,
    ):
        """
        # Get Access Tokens via Auth
        ### by different:
        - ### Methods
        - ### Roles

        ```
        - method: AuthMethodEnum
        - role: AccessRoleEnum

        * payload: AccessRequestDTO
        * return: AccessResponseDTO
        ```
        """
        return await AuthApiService().access(method, role, payload)

    @staticmethod
    @r.post(
        '/refresh/{role}/',
        response_model=auth_dto.RefreshResponseDTO,
        status_code=200,
    )
    async def refresh(
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.RefreshRequestDTO,
    ):
        """
        # Get Access Tokens via Refresh token

        ```
        * payload: RefreshRequestDTO
        * return: RefreshResponseDTO
        ```
        """
        return await AuthApiService().refresh(role, payload)
