from fastapi_babel import _


class UserMessage:
    @staticmethod
    def updated() -> str:
        return _('Profile data updated')

    @staticmethod
    def use_code_for_reset_password() -> str:
        return _('Use this code to reset password:')

    @staticmethod
    def code_is_valid() -> str:
        return _('Code is valid')

    @staticmethod
    def field_email_is_required() -> str:
        return _('Email is required')

    @staticmethod
    def field_phone_is_required() -> str:
        return _('Phone is required')
