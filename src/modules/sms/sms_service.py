from typing import Optional, List

from loguru import logger

from modules.sms.providers.base_provider import BaseProvider
from modules.sms.providers.twilio_provider import TwilioProvider
from modules.sms.providers.mailersend_provider import MailerSendProvider
from modules.sms.schemas.messages import SmsMessage


class SmsService:
    def __init__(self, provider: Optional[type[BaseProvider]] = TwilioProvider, message: Optional[SmsMessage] = None):
        self.provider: Optional[type[BaseProvider]] = provider
        self.message: SmsMessage = message or SmsMessage()
        self.provider_list: List[type[BaseProvider]] = [TwilioProvider, MailerSendProvider]

    async def send_message(self) -> bool:
        provider_instance: Optional[BaseProvider] = None

        try:
            provider_instance = self.provider()
        except Exception as e:
            logger.error(f'SmsService | init provider FAILED | ERROR: {e}')
            return False

        if provider_instance is None:
            return False

        try:
            return await provider_instance.send_message(self.message)
        except Exception as e:
            logger.error(f'SmsService | send message FAILED | ERROR: {e}')

        return False
