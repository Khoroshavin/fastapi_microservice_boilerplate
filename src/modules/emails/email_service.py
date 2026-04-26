from typing import Optional, List

from loguru import logger

from modules.emails.schemas.messages import EmailMessageDTO
from modules.emails.providers.base_provider import BaseProvider
from modules.emails.providers.smtp_provider import SmtpProvider

from modules.emails.providers.resend_provider import ResendProvider
from modules.emails.providers.sendgrid_provider import SendgridProvider
from modules.emails.providers.mailersend_provider import MailersendProvider


class EmailService:
    def __init__(self, provider: type[BaseProvider] = SmtpProvider, message: Optional[EmailMessageDTO] = None) -> None:
        self.provider: type[BaseProvider] = provider
        self.message = message or EmailMessageDTO()
        self.provider_list: List[type[BaseProvider]] = [
            SmtpProvider,
            ResendProvider,
            MailersendProvider,
            SendgridProvider,
        ]

    async def send_message(self) -> bool:
        provider_instance: Optional[BaseProvider] = None

        try:
            provider_instance = self.provider()
        except Exception as e:
            logger.error(f'EmailService | init provider FAILED | ERROR: {e}')
            return False

        if provider_instance is None:
            return False

        try:
            return await provider_instance.send_message(self.message)
        except Exception as e:
            logger.error(f'EmailService | send message FAILED | ERROR: {e}')

        return False
