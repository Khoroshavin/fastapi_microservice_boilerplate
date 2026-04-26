from typing import Optional

from fastapi_babel.helpers import use_babel

from fastapi.responses import JSONResponse
from fastapi import Request

from core.cache import Cache
from loguru import logger

from domains.users.dto import user_dto
from domains.users.dto import user_verification_dto
from domains.users.models import user_models

from domains.users.exceptions.user_exceptions import UserException
from domains.users.messages.verification_messages import VerificationMessage
from domains.users.exceptions.verification_exceptions import VerificationException

from domains.auth import enums as auth_enums

from domains.users import tasks


class UserAPIVerifyService:
    def __init__(self):
        self.service: str = 'UserAPIVerifyService'

    async def verify_email_request(
        self,
        payload: user_verification_dto.UserVerifyRequestRequestDTO,
        request: Request,
    ) -> JSONResponse:
        """
        Verify email request - send verify email
        """
        user_model: Optional[user_models.User] = await user_models.User.first(email=payload.id)

        if not user_model:
            raise UserException.not_found()

        if user_model.is_email_verified:
            raise VerificationException.email_already_verified()

        babel = use_babel(request)
        locale = babel.locale or 'en'

        await tasks.send_verification_email(kwargs={'user_uid': user_model.uid, 'locale': locale})

        return JSONResponse(status_code=200, content={'detail': VerificationMessage.verification_email_sent()})

    async def verify_email_submit(self, payload: user_verification_dto.UserVerifySubmitRequestDTO) -> JSONResponse:
        """
        Verify email submit - input verify code from email -> mark user email as verified
        """

        o: str = f'{self.service} | verify_email_submit'

        user_model: Optional[user_models.User] = await user_models.User.first(email=payload.id)

        if not user_model:
            raise UserException.not_found()

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.verify_code_email}:{payload.code}'

        code: Optional[str] = await cache.get(cache_key)

        if not code:
            raise VerificationException.invalid_code()

        update_schema: dict = user_dto.UserUpdate(is_email_verified=True).model_dump(mode='json', exclude_unset=True)
        is_updated: Optional[user_models.User] = await user_models.User.update(user_model.uid, update_schema)

        if not is_updated:
            logger.warning(f'{o} | Entity is not updated, entity: {user_model}')
            raise VerificationException.failed()

        await cache.delete(cache_key)

        return JSONResponse(status_code=200, content={'detail': VerificationMessage.email_verified()})

    async def verify_phone_request(self, payload: user_verification_dto.UserVerifyRequestRequestDTO) -> JSONResponse:
        """
        Verify phone request - send verify sms
        """
        user_model: Optional[user_models.User] = await user_models.User.first(phone=payload.id)

        if not user_model:
            raise UserException.not_found()

        if user_model.is_phone_verified:
            raise VerificationException.phone_already_verified()

        await tasks.send_verification_sms({'user_uid': user_model.uid})

        return JSONResponse(status_code=200, content={'detail': VerificationMessage.verification_code_sent()})

    async def verify_phone_submit(self, payload: user_verification_dto.UserVerifySubmitRequestDTO) -> JSONResponse:
        """
        Verify phone submit by sms code -> mark user email as verified
        """

        o: str = f'{self.service} | verify_phone_submit'

        user_model: Optional[user_models.User] = await user_models.User.first(phone=payload.id)

        if not user_model:
            raise UserException.not_found()

        if user_model.is_phone_verified:
            raise VerificationException.phone_already_verified()

        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.verify_code_phone}:{payload.code}'

        code: Optional[str] = await cache.get(cache_key)
        if not code:
            raise UserException.invalid_code()

        update_schema: dict = user_dto.UserUpdate(is_phone_verified=True).model_dump(mode='json', exclude_unset=True)

        is_updated: Optional[user_models.User] = await user_models.User.update(user_model.uid, update_schema)
        if not is_updated:
            logger.warning(f'{o} | Entity is not updated, entity: {user_model}')
            raise VerificationException.failed()

        await cache.delete(cache_key)

        return JSONResponse(status_code=200, content={'detail': VerificationMessage.phone_verified()})

    async def validate_verification_code(
        self,
        payload: user_verification_dto.UserVerifyCodeRequestDTO,
        method: auth_enums.AuthMethodEnum,
    ) -> JSONResponse:
        code: Optional[str] = None
        cache: Cache = Cache()

        if method == auth_enums.AuthMethodEnum.email:
            code = await cache.get(f'{cache.keys.verify_code_email}:{payload.code}')
        if method == auth_enums.AuthMethodEnum.phone:
            code = await cache.get(f'{cache.keys.verify_code_phone}:{payload.code}')

        if not code:
            raise UserException.invalid_code()

        return JSONResponse(status_code=200, content={'detail': VerificationMessage.valid_code()})
