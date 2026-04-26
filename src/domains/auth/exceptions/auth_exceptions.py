from fastapi import status

from core.exceptions.base_exception import BaseException
from domains.auth.messages.auth_messages import AuthMessage


class AuthException:
    @staticmethod
    def sign_up_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, AuthMessage.sign_up_failed())

    @staticmethod
    def sign_in_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, AuthMessage.sign_in_failed())

    @staticmethod
    def role_not_allowed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, AuthMessage.role_not_allowed())

    @staticmethod
    def platform_not_allowed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, AuthMessage.platform_not_allowed())
