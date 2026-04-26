from fastapi import status

from core.exceptions.base_exception import BaseException
from domains.users.messages.password_messages import PasswordMessages


class PasswordException:
    @staticmethod
    def password_forgot_request_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, PasswordMessages.password_forgot_request_failed())

    @staticmethod
    def password_forgot_submit_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, PasswordMessages.password_forgot_submit_failed())

    @staticmethod
    def password_not_changed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, PasswordMessages.password_not_changed())
