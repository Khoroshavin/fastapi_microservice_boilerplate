from typing import Optional
from abc import ABC, abstractmethod

from fastapi import Request

from core.settings import settings

from domains.auth.dto import sso_dto


class SSOBaseProvider(ABC):
    def __init__(self):
        self.service: str = 'BaseSSOProvider'
        self.result: sso_dto.SSOResultDTO = sso_dto.SSOResultDTO(is_success=False)

    def _build_redirect_url(self, params: Optional[str] = None) -> None:
        """Redirect url to frontend"""
        redirect_str_url: str = f'{settings.FRONTEND_DOMAIN}/auth/callback?is_success={self.result.is_success}'
        if params:
            redirect_str_url += f'&{params}'

        self.result.redirect_url = redirect_str_url

    @abstractmethod
    async def link(self) -> str:
        pass

    @abstractmethod
    async def callback(self, request: Request) -> Optional[sso_dto.SSOResultDTO]:
        pass
