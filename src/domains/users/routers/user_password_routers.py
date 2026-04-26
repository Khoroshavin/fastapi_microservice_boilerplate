from typing import Annotated

from fastapi import APIRouter, Depends, Request

from modules.security.guards.user_guards import UserGuards

from core.exceptions.common_exception import CommonException

from domains.auth import enums as auth_enums

from domains.users.dto import user_dto
from domains.users.dto import user_password_dto
from domains.users.models import user_models
from domains.users.services.user_api_password_service import UserAPIPasswordService


class UserPasswordRouter:
    r: APIRouter = APIRouter(
        prefix='/user/password',
        tags=['user password v1'],
    )

    @staticmethod
    @r.post(
        '/set/',
        summary='User password set',
        response_model=user_dto.ResponseMessageDTO,
    )
    async def password_set(
        payload: user_password_dto.UserPasswordSetRequestDTO,
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
    ):
        """
        # Set user password
        This endpoint is used to set a password for the user who does not it yet.
        ```
        * payload: UserPasswordSetRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        return await UserAPIPasswordService().password_set(user, payload)

    @staticmethod
    @r.post(
        '/change/',
        summary='User password change',
        response_model=user_dto.ResponseMessageDTO,
    )
    async def password_change(
        payload: user_password_dto.UserPasswordChangeRequestDTO,
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
    ):
        """
        # Change user password
        This endpoint is used to change the password for the authenticated user.
        It requires the user to be authenticated and provide the current password.
        ```
        * payload: UserPasswordChangeRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        return await UserAPIPasswordService().password_change(user, payload)

    @staticmethod
    @r.post(
        '/forgot/request/{method}/',
        summary='User password forgot request',
        response_model=user_dto.ResponseMessageDTO,
    )
    async def password_forgot_request(
        request: Request,
        payload: user_password_dto.UserVerifyRequestRequestDTO,
        method: auth_enums.AuthMethodEnum,
    ):
        """
        # Request user password forgot by a specific method.

        ## id: identificator per method (email or phone).
        ```
        * payload: UserVerifyRequestRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        if method == auth_enums.AuthMethodEnum.email:
            return await UserAPIPasswordService().password_forgot_email_request(payload, request)
        elif method == auth_enums.AuthMethodEnum.phone:
            return await UserAPIPasswordService().password_forgot_phone_request(payload)
        else:
            raise CommonException.method_not_allowed()

    @staticmethod
    @r.post(
        '/forgot/validate/code/',
        summary='User password forgot validate verif code',
        response_model=user_dto.ResponseMessageDTO,
    )
    async def password_forgot_validate(
        payload: user_password_dto.UserForgotVerifCodeRequestDTO,
        method: auth_enums.AuthMethodEnum,
    ):
        """
        # Validate user password forgot verification code
        ```
        * payload: UserForgotVerifCodeRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        return await UserAPIPasswordService().password_forgot_validate_code(payload, method)

    @staticmethod
    @r.post(
        '/forgot/submit/{method}/',
        summary='User password forgot submit',
        response_model=user_dto.ResponseMessageDTO,
    )
    async def password_forgot_submit(
        payload: user_password_dto.UserForgotSubmitRequestDTO, method: auth_enums.AuthMethodEnum
    ):
        """
        # Submit user password forgot request by a specific method.
        ## id: identificator per method (email or phone).
        ```
        * payload: UserForgotSubmitRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        if method == auth_enums.AuthMethodEnum.email:
            return await UserAPIPasswordService().password_forgot_email_submit(payload)
        elif method == auth_enums.AuthMethodEnum.phone:
            return await UserAPIPasswordService().password_forgot_phone_submit(payload)
        else:
            raise CommonException.method_not_allowed()
