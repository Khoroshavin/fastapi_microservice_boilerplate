from typing import List

import resend

from core.settings import settings
from core.settings import resend_settings
from loguru import logger

from modules.emails.providers.base_provider import BaseProvider
from modules.emails.schemas.messages import EmailMessageDTO


class ResendProvider(BaseProvider):
    # DOCS:     https://resend.com/docs/send-with-fastapi
    # REQUIRED: credentials -> base.settings.ResendSettings

    def __init__(self):
        self.service: str = 'Resend provider'

    async def send_message(
        self,
        message: EmailMessageDTO,
    ) -> bool:
        o: str = f'{self.service} | send_message'

        try:
            params: resend.Emails.SendParams = {
                'from': f'{settings.PROJECT_NAME} <{resend_settings.RESEND_FROM_EMAIL}>',
                'to': [message.recipient_email],
                'subject': message.subject,
                'html': message.body_html,
            }
            response: resend.Emails.SendResponse = resend.Emails.send(params)
            logger.debug(f'Response {response}')
            return True
        except Exception as e:
            logger.error(f'{o} | FAILED, message: {message}, Error: {e}')
            return False

    async def send_batch(
        self,
        messages: List[EmailMessageDTO],
    ) -> bool:
        o: str = f'{self.service} | send_batch'

        if len(messages) > 100:
            logger.warning(f'{o} | too much messages ({len(messages)}), limit is: 100')
            return False

        try:
            params: List[resend.Emails.SendParams] = [
                {
                    'from': f'{settings.PROJECT_NAME} <{resend_settings.RESEND_FROM_EMAIL}>',
                    'to': [message.recipient_email],
                    'subject': message.subject,
                    'html': message.body_html,
                }
                for message in messages
            ]
            response = resend.Batch.send(params)
            logger.debug(f'Response {response}')
            return True

        except Exception as e:
            logger.error(f'{o} | FAILED Error: {e}')
            return False
