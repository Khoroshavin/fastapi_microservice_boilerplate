from typing import Optional

from fastapi_babel import _
from fastapi import status

from core.exceptions.base_exception import BaseException


class PasswordException:
    @staticmethod
    def password_min_len(minimum: Optional[int] = 8):
        return BaseException(
            status.HTTP_400_BAD_REQUEST, str(_('The minimum password length is ') + f'{minimum} ' + _('characters'))
        )

    @staticmethod
    def password_max_len():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password too long')))

    @staticmethod
    def password_digits():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password must contain digits')))

    @staticmethod
    def password_lower():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password must contain lower case letters')))

    @staticmethod
    def password_upper():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password must contain upper case letters')))

    @staticmethod
    def password_empty():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password must not be empty')))

    @staticmethod
    def password_type():
        return BaseException(status.HTTP_400_BAD_REQUEST, str(_('Password must be a string')))
