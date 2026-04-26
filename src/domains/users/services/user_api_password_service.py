from typing import Optional

from fastapi.responses import JSONResponse
from fastapi import Request

from fastapi_babel.helpers import use_babel

from core.cache import Cache

from domains.users.dto import user_password_dto
from domains.users.models import user_models
from domains.users.messages.user_messages import UserMessage
from domains.users.messages.password_messages import PasswordMessages
from domains.users.exceptions.user_exceptions import UserException
from domains.users.exceptions.password_exceptions import PasswordException

from domains.auth import enums as auth_enums

from modules.utils import code_utils
from modules.sms.sms_service import SmsService
from modules.security.password.password import Password

from domains.users import tasks


class UserAPIPasswordService:
    def __init__(self):
        self.service: str = 'UserAPIPasswordService'

    async def password_set(
        self,
        user_model: user_models.User,
        payload: user_password_dto.UserPasswordSetRequestDTO,
    ) -> JSONResponse:
        """
        Set a user password
        """

        if user_model.password:
            raise UserException.password_already_set()

        Password().is_strength(payload.password)

        user_data: dict = user_password_dto.UserPasswordSetRequestDTO(
            password=Password().hash(payload.password)
        ).model_dump(mode='json', exclude_unset=True)

        is_updated: Optional[user_models.User] = await user_models.User.update(user_model.uid, user_data)
        if not is_updated:
            raise PasswordException.password_forgot_submit_failed()

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_set()})

    async def password_change(
        self, user_model: user_models.User, payload: user_password_dto.UserPasswordChangeRequestDTO
    ) -> JSONResponse:
        """
        Change user password
        """

        if not user_model.password:
            raise UserException.no_password()

        Password().is_strength(payload.new_password)

        Password().hash_verify(payload.old_password, user_model.password)

        if payload.old_password == payload.new_password:
            raise UserException.new_password_is_same()

        hashed_password: str = Password().hash(payload.new_password)

        user_data: dict = user_password_dto.UserPasswordSetRequestDTO(password=hashed_password).model_dump(
            mode='json', exclude_unset=True
        )

        is_updated: Optional[user_models.User] = await user_models.User.update(user_model.uid, user_data)

        if not is_updated:
            raise PasswordException.password_not_changed()

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_changed()})

    async def password_forgot_email_request(
        self,
        payload: user_password_dto.UserVerifyRequestRequestDTO,
        request: Request,
    ) -> JSONResponse:
        """
        Request to send verif code forgot password
        """

        user_model: Optional[user_models.User] = await user_models.User.first(email=payload.id)

        if not user_model:
            raise UserException.not_found()

        if not user_model.email:
            raise UserException.no_email_added()

        babel = use_babel(request)
        locale = babel.locale or 'en'

        await tasks.send_forgot_password_email({'user_uid': user_model.uid, 'locale': locale})

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_forgot_email_sent()})

    async def password_forgot_phone_request(
        self, payload: user_password_dto.UserVerifyRequestRequestDTO
    ) -> JSONResponse:
        """
        Request to send verif code forgot password
        """

        user_model: Optional[user_models.User] = await user_models.User.first(phone=payload.id)

        if not user_model:
            raise UserException.not_found()

        if not user_model.phone:
            raise UserException.no_phone_added()

        verif_code: str = code_utils.Code().generate_verif_code()

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.forgot_password_phone}:{verif_code}'

        is_code_set: bool = await cache.set(
            cache_key,
            str(user_model.uid),
            cache.expiration.hours_1.value,
        )
        if not is_code_set:
            raise PasswordException.password_forgot_request_failed()

        sms: SmsService = SmsService()
        sms.message.recipient = user_model.phone
        sms.message.body = f'{UserMessage.use_code_for_reset_password()} {verif_code}'
        is_sent: bool = await sms.send_message()

        if not is_sent:
            raise PasswordException.password_forgot_request_failed()

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_forgot_sms_sent()})

    async def password_forgot_validate_code(
        self,
        payload: user_password_dto.UserForgotVerifCodeRequestDTO,
        method: auth_enums.AuthMethodEnum,
    ) -> JSONResponse:
        """
        Check if a code is valid
        """

        is_valid: bool = False

        cache: Cache = Cache()

        if method == auth_enums.AuthMethodEnum.email:
            is_valid: bool = await cache.is_exist(f'{cache.keys.forgot_password_email}:{payload.code}')
        if method == auth_enums.AuthMethodEnum.phone:
            is_valid: bool = await cache.is_exist(f'{cache.keys.forgot_password_phone}:{payload.code}')

        if not is_valid:
            raise UserException.invalid_code()

        return JSONResponse(status_code=200, content={'detail': UserMessage.code_is_valid()})

    async def password_forgot_email_submit(self, payload: user_password_dto.UserForgotSubmitRequestDTO) -> JSONResponse:
        """
        Update forgotten password by email
        """

        user_model: Optional[user_models.User] = await user_models.User.first(email=payload.id)

        if not user_model:
            raise UserException.not_found()

        Password().is_strength(payload.password)

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.forgot_password_email}:{payload.code}'

        code: Optional[str] = await cache.get(cache_key)

        if not code:
            raise UserException.invalid_code()

        hashed_password: str = Password().hash(payload.password)

        is_updated: Optional[user_models.User] = await user_models.User.update(
            user_model.uid, {'password': hashed_password}
        )
        if not is_updated:
            raise PasswordException.password_forgot_submit_failed()

        await cache.delete(cache_key)

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_changed()})

    async def password_forgot_phone_submit(self, payload: user_password_dto.UserForgotSubmitRequestDTO) -> JSONResponse:
        """
        Update forgotten password by phone
        """

        user_model: Optional[user_models.User] = await user_models.User.first(phone=payload.id)

        if not user_model:
            raise UserException.not_found()

        Password().is_strength(payload.password)

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.forgot_password_phone}:{payload.code}'
        code: Optional[str] = await cache.get(cache_key)

        if not code:
            raise UserException.invalid_code()

        hashed_password: str = Password().hash(payload.password)

        is_updated: Optional[user_models.User] = await user_models.User.update(
            user_model.uid, {'password': hashed_password}
        )

        if not is_updated:
            raise PasswordException.password_forgot_submit_failed()

        await cache.delete(cache_key)

        return JSONResponse(status_code=200, content={'detail': PasswordMessages.password_updated()})
