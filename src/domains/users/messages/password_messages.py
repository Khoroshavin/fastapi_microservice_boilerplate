from fastapi_babel import _


class PasswordMessages:
    @staticmethod
    def same_passwords() -> str:
        return _('New password must be different from the old one')

    @staticmethod
    def password_changed() -> str:
        return _('Password changed successfully')

    @staticmethod
    def password_not_changed() -> str:
        return _('Password change failed')

    @staticmethod
    def password_set() -> str:
        return _('Password set successfully')

    @staticmethod
    def password_updated() -> str:
        return _('Password updated successfully')

    @staticmethod
    def password_forgot_sms_sent() -> str:
        return _('Password forgot sms sent')

    @staticmethod
    def password_forgot_email_sent() -> str:
        return _('Password forgot email sent')

    @staticmethod
    def password_forgot_request_failed() -> str:
        return _('Password forgot request failed')

    @staticmethod
    def password_forgot_submit_failed() -> str:
        return _('Password forgot submit failed')
