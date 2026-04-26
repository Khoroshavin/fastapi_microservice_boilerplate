import aiofiles

from typing import Optional
from jinja2 import Template

from fastapi_babel import Babel, _
from fastapi_babel.helpers import context_var

from loguru import logger

from core.cache import Cache
from core.settings import mail_settings
from core.configs.babel import babel_config

from domains.users.models import user_models

from modules.emails.email_service import EmailService
from modules.utils import code_utils


class EmailAccountService:
    def __init__(self):
        self.service: str = 'Email Account Service'
        self.mailer: EmailService = EmailService()

    async def verify_email(self, user_uid: str, locale: Optional[str] = 'en') -> bool:
        """
        Send email verification code to user email
        """
        o: str = f'{self.service} | verify_email'

        logger.debug(f'{o} | STARTED')

        babel: Babel = Babel(babel_config)
        babel.locale = locale
        context_var.set(babel.gettext)

        user_model: Optional[user_models.User] = await user_models.User.first(uid=user_uid)
        if not user_model:
            return False

        verif_code: str = code_utils.Code().generate_verif_code()

        cache: Cache = Cache()

        is_code_set: bool = await cache.set(
            f'{cache.keys.verify_code_email}:{verif_code}',
            f'{user_model.uid}',
            cache.expiration.hours_1.value,
        )
        if not is_code_set:
            logger.warning(
                f'{o} | Verification code is not set in cache, entity: {str(user_model)}, verif_code: {verif_code}'
            )
            return False

        subject = str(_('Verify your email for ')) + str(mail_settings.MAIL_COMPANY_NAME)

        async with aiofiles.open('domains/communications/emailing/templates/verify_email.html', 'r') as f:
            template = Template(await f.read())

        body = template.render(
            MAIL_COMPANY_NAME=mail_settings.MAIL_COMPANY_NAME,
            TITLE=_('Verify your email'),
            ACTION=_('To verify your email, use the confirmation code below in the app.'),
            NON_ACTION=_('If you have not requested this, please ignore this email. Nothing will change.'),
            CTA=_('Verify email'),
            SENT=_('Sent by'),
            CODE=verif_code,
            # URL=url,
        )

        self.mailer.message.recipient_email = user_model.email
        self.mailer.message.subject = subject
        self.mailer.message.body_html = body

        is_sent = await self.mailer.send_message()

        return is_sent

    async def forgot_password(self, user_uid: str, locale: Optional[str] = 'en') -> bool:
        """
        Send email verification code to user email
        """

        o: str = f'{self.service} | forgot_password'

        user_model: Optional[user_models.User] = await user_models.User.first(uid=user_uid)
        if not user_model:
            return False

        verif_code: str = code_utils.Code().generate_verif_code()

        cache: Cache = Cache()
        is_code_set: bool = await cache.set(
            f'{cache.keys.forgot_password_email}:{verif_code}',
            f'{user_model.uid}',
            cache.expiration.hours_1.value,
        )

        if not is_code_set:
            logger.debug(f'{o} | Verification code is not set in cache, entity: {user_model}, verif_code: {verif_code}')
            return False

        babel: Babel = Babel(babel_config)
        babel.locale = locale
        context_var.set(babel.gettext)

        subject = str(_('Verify your email for ')) + str(mail_settings.MAIL_COMPANY_NAME)

        async with aiofiles.open('domains/communications/emailing/templates/forgot_password.html', 'r') as f:
            template = Template(await f.read())

        body = template.render(
            MAIL_COMPANY_NAME=mail_settings.MAIL_COMPANY_NAME,
            TITLE=_('Verify your email'),
            ACTION=_('To verify your email, use the confirmation code below in the app.'),
            NON_ACTION=_('If you have not requested this, please ignore this email. Nothing will change.'),
            CTA=_('Verify email'),
            SENT=_('Sent by'),
            CODE=verif_code,
            # URL=url,
        )

        self.mailer.message.recipient_email = user_model.email
        self.mailer.message.subject = subject
        self.mailer.message.body_html = body

        is_sent = await self.mailer.send_message()

        return is_sent
