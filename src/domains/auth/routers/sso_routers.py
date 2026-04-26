from typing import Optional

from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse, JSONResponse

from loguru import logger

from domains.auth.exceptions.auth_exceptions import AuthException
from domains.auth.dto import sso_dto
from domains.auth.dto import auth_dto
from domains.auth import enums as auth_enums
from domains.auth.services.sso import enums as sso_enums
from domains.auth.services.sso.providers import SSOProviders

from domains.users.models import user_models

from modules.security.tokens.jwt import JWT


class SSORouter:
    r: APIRouter = APIRouter(prefix='/sso', tags=['sso'])

    #
    @staticmethod
    @r.get(
        '/link/{provider}/',
        response_model=sso_dto.SSOLinkDTO,
        summary='Get provider auth redirection url',
    )
    async def link(provider: sso_enums.SSOProviderEnum):
        """
        # Get SSO redirection a link for the specified provider.
        """
        provider_instance = SSOProviders().get_provider_instance(provider)
        return JSONResponse(content={'link': await provider_instance.link()}, status_code=200)

    #
    @staticmethod
    @r.get(
        '/callback/{platform}/{provider}/',
        response_model=auth_dto.AccessResponseDTO,
        summary='SSO authentication callback',
    )
    async def auth_callback(
        request: Request, provider: sso_enums.SSOProviderEnum, platform: sso_enums.SSOPlatformEnum
    ) -> RedirectResponse | JSONResponse:
        """
        # Authentication via SSO per platform and provider.

        ```
        for mobile platform returns tokens.
        ```

        ```
        for web platform redirects to frontend with tokens in query params.
        ```

        """
        o: str = 'SSORouter auth_callback'

        provider_instance = SSOProviders().get_provider_instance(provider)

        result: Optional[sso_dto.SSOResultDTO] = await provider_instance.callback(request)

        logger.debug(f'{o} | SSO RESULT: {result}')

        if not result or result.is_success is False:
            raise AuthException.sign_in_failed()

        user: Optional[user_models.User] = await user_models.User.get_or_create(
            {'email': result.email},
            {
                'email': result.email,
                'name': result.name,
                'surname': result.surname,
                'is_email_verified': result.is_email_verified,
            },
        )
        if not user:
            raise AuthException.sign_in_failed()

        # GENERATE TOKENS FOR USER ACCESS
        jwt: JWT = JWT()
        access: str = jwt.create_access_token('uid', auth_enums.AccessRoleEnum.USER.value)
        refresh: str = jwt.create_refresh_token('uid', auth_enums.AccessRoleEnum.USER.value)

        # RESPONSE BASED ON PLATFORM
        if platform == sso_enums.SSOPlatformEnum.WEB:  # REDIRECT TO FRONTEND
            return RedirectResponse(url=f'{result.redirect_url}&access={access}&refresh={refresh}')

        elif platform == sso_enums.SSOPlatformEnum.MOBILE:  # RETURN TOKENS AS RESPONSE
            return JSONResponse(
                content={
                    'access': access,
                    'refresh': refresh,
                },
                status_code=200,
            )

        else:
            raise AuthException.platform_not_allowed()
