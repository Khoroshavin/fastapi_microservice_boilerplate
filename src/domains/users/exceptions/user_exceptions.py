from fastapi_babel import _
from fastapi import status

from core.exceptions.base_exception import BaseException


class UserException:
    @staticmethod
    def not_found() -> BaseException:
        return BaseException(status.HTTP_404_NOT_FOUND, _('User not found'))

    @staticmethod
    def already_registered() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('The user is already registered'))

    @staticmethod
    def already_exists() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('The user with this credentials is already exists'))

    @staticmethod
    def registration_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Registration failed'))

    @staticmethod
    def not_activated() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Account not activated'))

    @staticmethod
    def email_not_verified() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Email not verified'))

    @staticmethod
    def phone_not_verified() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Phone not verified'))

    @staticmethod
    def auth_wrong_credentials() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Login failed, please check username and password'))

    @staticmethod
    def incorrect_credentials() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Incorrect credentials'))

    @staticmethod
    def not_deleted() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Account could not be deleted, please try again later'))

    @staticmethod
    def password_not_changed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Password has not been not changed'))

    @staticmethod
    def password_required() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Password is required'))

    @staticmethod
    def invalid_code() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Invalid code'))

    @staticmethod
    def no_password() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Password is not have been set yet'))

    @staticmethod
    def password_already_set() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Password is already have been set'))

    @staticmethod
    def new_password_is_same() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('New password cant be same as the old one'))

    @staticmethod
    def update_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('User update failed'))

    @staticmethod
    def no_phone_added() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Phone number is not added yet'))

    @staticmethod
    def no_email_added() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('Email is not added yet'))

    @staticmethod
    def deletion_failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, _('User deletion failed'))
