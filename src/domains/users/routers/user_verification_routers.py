from fastapi import APIRouter, Request

from core.exceptions.common_exception import CommonException

from domains.auth import enums as auth_enums

from domains.users.dto import user_verification_dto
from domains.users.services.user_api_verify_service import UserAPIVerifyService


class UserVerificationRouter:
    r: APIRouter = APIRouter(
        prefix='/user/verify',
        tags=['user verify v1'],
    )

    @staticmethod
    @r.post(
        '/request/{method}/',
        summary='Verify User request',
        response_model=user_verification_dto.ResponseMessageDTO,
    )
    async def verify_request(
        request: Request,
        payload: user_verification_dto.UserVerifyRequestRequestDTO,
        method: auth_enums.AuthMethodEnum,
    ):
        """
        # Verify a user request by a specific method.
        ## id: identificator per method (email or phone).
        ```
        * payload: UserVerifyRequestRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        if method == auth_enums.AuthMethodEnum.email:
            return await UserAPIVerifyService().verify_email_request(payload, request)
        elif method == auth_enums.AuthMethodEnum.phone:
            return await UserAPIVerifyService().verify_phone_request(payload)
        else:
            raise CommonException.method_not_allowed()

    @staticmethod
    @r.post(
        '/validate/code/{method}/',
        summary='Validate verification code',
        response_model=user_verification_dto.ResponseMessageDTO,
    )
    async def verify_validate_code(
        payload: user_verification_dto.UserVerifyCodeRequestDTO, method: auth_enums.AuthMethodEnum
    ):
        """
        # Validate verification code
        ```
        * payload: UserVerifyCodeRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        return await UserAPIVerifyService().validate_verification_code(payload, method)

    @staticmethod
    @r.post(
        '/submit/{method}/',
        summary='Verify User submit',
        response_model=user_verification_dto.ResponseMessageDTO,
    )
    async def verify_submit(
        payload: user_verification_dto.UserVerifySubmitRequestDTO, method: auth_enums.AuthMethodEnum
    ):
        """
        # Verify user submit by specific method
        ## id: identificator per method (email or phone).
        ```
        * payload: UserVerifySubmitRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        if method == auth_enums.AuthMethodEnum.email:
            return await UserAPIVerifyService().verify_email_submit(payload)
        elif method == auth_enums.AuthMethodEnum.phone:
            return await UserAPIVerifyService().verify_phone_submit(payload)
        else:
            raise CommonException.method_not_allowed()
