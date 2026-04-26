from fastapi import status

from core.exceptions.base_exception import BaseException

from domains.users.messages.user_messages import UserMessage


class UserAuthException:
    @staticmethod
    def field_email_is_required() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, UserMessage.field_email_is_required())

    @staticmethod
    def field_phone_is_required() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, UserMessage.field_phone_is_required())
