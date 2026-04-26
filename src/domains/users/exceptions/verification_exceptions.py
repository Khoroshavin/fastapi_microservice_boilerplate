from fastapi import status

from core.exceptions.base_exception import BaseException

from domains.users.messages.verification_messages import VerificationMessage


class VerificationException:
    @staticmethod
    def verification_code_not_sent() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.verification_code_not_sent())

    @staticmethod
    def verification_email_not_sent() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.verification_email_not_sent())

    @staticmethod
    def email_already_verified() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.email_already_verified())

    @staticmethod
    def phone_already_verified() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.phone_already_verified())

    @staticmethod
    def invalid_code() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.invalid_code())

    @staticmethod
    def failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, VerificationMessage.failed())
