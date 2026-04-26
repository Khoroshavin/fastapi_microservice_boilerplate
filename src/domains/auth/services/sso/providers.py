from typing import Optional

from domains.auth.exceptions.auth_exceptions import AuthException
from domains.auth.services.sso import enums as sso_enums
from domains.auth.services.sso.base_provider import SSOBaseProvider
from domains.auth.services.sso.google_provider import SSOGoogleProvider


class SSOProviders:
    def __init__(self):
        self.service: str = 'SSOProviders'
        self.provider_registry: dict = {
            sso_enums.SSOProviderEnum.GOOGLE: SSOGoogleProvider(),
        }

    def get_provider_instance(self, provider: sso_enums.SSOProviderEnum) -> Optional[SSOBaseProvider]:
        if provider not in self.provider_registry:
            raise AuthException.sign_in_failed()
        return self.provider_registry[provider]
