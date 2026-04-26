from typing import Optional

from fastapi import Request
import httpx

from core.settings import settings
from core.settings import sso_google_settings
from loguru import logger

from domains.auth.services.sso.base_provider import SSOBaseProvider
from domains.auth.dto import sso_dto


class SSOGoogleProvider(SSOBaseProvider):
    """Google SSO service Provider"""

    def __init__(self):
        super().__init__()
        self.service: str = 'SSOGoogleProvider'

    #
    async def link(self) -> str:
        return f'https://accounts.google.com/o/oauth2/auth?client_id={sso_google_settings.SSO_GOOGLE_CLIENT_ID}&redirect_uri={settings.BACKEND_DOMAIN}/{sso_google_settings.SSO_GOOGLE_CALLBACK_URL}&response_type=code&scope=openid email profile'

    #
    async def callback(self, request: Request) -> Optional[sso_dto.SSOResultDTO]:
        o: str = 'SSOGoogle callback'
        logger.debug(f'{o} | STARTED')

        code: str | None = request.query_params.get('code')
        if not code:
            logger.debug(f'{o} | ERROR: code is missing! query_params: {request.query_params}')
            self._build_redirect_url()
            return self.result

        # GET USER ACCESS TOKEN
        access_token_payload: dict = {
            'code': code,
            'client_id': sso_google_settings.SSO_GOOGLE_CLIENT_ID,
            'client_secret': sso_google_settings.SSO_GOOGLE_CLIENT_SECRET,
            'redirect_uri': f'{settings.BACKEND_DOMAIN}/api/v1/sso/callback/web/google/',
            'grant_type': 'authorization_code',
        }

        async with httpx.AsyncClient() as client:
            token_response = await client.post(sso_google_settings.SSO_GOOGLE_TOKEN_URL, data=access_token_payload)
        logger.debug(f'{o} | user token, token_response: {token_response}')

        if not token_response:
            self._build_redirect_url()
            return self.result

        if token_response.status_code != 200:
            print('Status code:', token_response.status_code)
            print('Response body:', token_response.json())
            self._build_redirect_url()
            return self.result

        token_response = token_response.json()
        logger.debug(f'{o} | ERROR: OauthGoogle token response token_response: {token_response}')

        access: Optional[str] = token_response.get('access_token', None)
        token_type: Optional[str] = token_response.get('token_type', None)

        if not access or not token_type:
            logger.debug(
                f'{o} | ERROR: OauthGoogle access token or token type is missing! token_response: {token_response}'
            )
            self._build_redirect_url()
            return self.result

        # GET USER INFO
        async with httpx.AsyncClient() as client:
            user_info_response = await client.get(
                'https://www.googleapis.com/oauth2/v3/userinfo?alt=json',
                headers={
                    'Authorization': f'{token_type} {access}',
                },
            )
        logger.debug(f'{o} | user_info_response user_info_response: {user_info_response}')

        if not user_info_response or user_info_response.status_code != 200:
            logger.debug(f'{o} | ERROR: Failed to fetch user info!')
            self._build_redirect_url()
            return self.result

        user_info_response = user_info_response.json()

        if not user_info_response.get('email', None):
            logger.debug(f'{o} | ERROR: User email is missing! user_info_response: {user_info_response}')
            self._build_redirect_url()
            return self.result

        self._build_redirect_url()
        self.result.is_success = True

        # TODO: ADD CHECK FOR LENGTH AND HANDLE IT!
        self.result.email = user_info_response.get('email')
        self.result.is_email_verified = user_info_response.get('email_verified', False)
        self.result.name = user_info_response.get('given_name', None)
        self.result.surname = user_info_response.get('family_name', None)
        self.result.full_name = user_info_response.get('name', None)

        return self.result


sso_google = SSOGoogleProvider()
