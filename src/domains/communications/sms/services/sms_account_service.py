from typing import Optional

from fastapi_babel import Babel
from fastapi_babel.helpers import context_var

from core.cache import Cache
from loguru import logger
from core.configs.babel import babel_config

from domains.users.models import user_models
from domains.users.messages.user_messages import UserMessage


from modules.sms.sms_service import SmsService
from modules.utils import code_utils


class SmsAccountService:
    def __init__(self) -> None:
        self.service: str = 'SmsAccountService'

    async def verify_phone(self, user_uid: str, locale: Optional[str] = 'en') -> bool:
        """
        Send sms verification code to the user phone number
        """
        o: str = f'{self.service} | verify_phone'

        user_model: Optional[user_models.User] = await user_models.User.first(uid=user_uid)
        if not user_model:
            return False

        verif_code: str = code_utils.Code().generate_verif_code()

        cache: Cache = Cache()

        is_code_set: bool = await cache.set(
            f'{cache.keys.verify_code_phone}:{verif_code}',
            f'{user_model.uid}',
            cache.expiration.hours_1.value,
        )
        if not is_code_set:
            logger.warning(
                f'{o} | Verification code is not set in cache, entity: {user_model}, verif_code: {verif_code}'
            )
            return False

        babel: Babel = Babel(babel_config)
        babel.locale = locale
        context_var.set(babel.gettext)

        sms: SmsService = SmsService()
        sms.message.recipient = user_model.phone
        sms.message.body = f'{UserMessage.use_code_for_reset_password()} {verif_code}'
        is_sent: bool = await sms.send_message()

        if not is_sent:
            logger.warning(f'{o} | Verification code is not sent, entity: {user_model}, verif_code: {verif_code}')
            return False

        return True
