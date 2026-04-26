from fastapi_babel import _


class VerificationMessage:
    @staticmethod
    def verification_email_sent() -> str:
        return _('Verification email sent')

    @staticmethod
    def verification_email_not_sent() -> str:
        return _('Verification email not sent, please try later.')

    @staticmethod
    def verification_code_sent() -> str:
        return _('Verification code sent')

    @staticmethod
    def verification_code_not_sent() -> str:
        return _('Verification code not sent, please try later.')

    @staticmethod
    def email_verified() -> str:
        return _('Email verified successfully')

    @staticmethod
    def phone_verified() -> str:
        return _('Phone verified successfully')

    @staticmethod
    def email_already_verified() -> str:
        return _('Email already verified')

    @staticmethod
    def phone_already_verified() -> str:
        return _('Phone already verified')

    @staticmethod
    def invalid_code() -> str:
        return _('Invalid code')

    @staticmethod
    def valid_code() -> str:
        return _('Code is valid')

    @staticmethod
    def failed() -> str:
        return _('Verification failed, please try later.')
