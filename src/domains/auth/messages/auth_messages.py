from fastapi_babel import _


class AuthMessage:
    @staticmethod
    def sign_up_failed() -> str:
        return _('Sign up failed')

    @staticmethod
    def sign_in_failed() -> str:
        return _('Sign in failed')

    @staticmethod
    def role_not_allowed() -> str:
        return _('Role is not allowed')

    @staticmethod
    def platform_not_allowed() -> str:
        return _('Platform is not allowed')
