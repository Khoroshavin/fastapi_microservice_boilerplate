from mailersend import MailerSendClient, SmsSendingBuilder

from loguru import logger

from core.settings import mailersend_settings
from modules.sms.providers.base_provider import BaseProvider
from modules.sms.schemas.messages import SmsMessage


class MailerSendProvider(BaseProvider):
    # DOCS:     https://github.com/mailersend/mailersend-python
    # REQUIRED: credentials -> base.settings.MailersendSettings

    def __init__(self):
        self.service: str = 'MailerSend'
        self.client: MailerSendClient = MailerSendClient(api_key=mailersend_settings.MAILERSEND_API_KEY)

    async def send_message(self, schema: SmsMessage) -> bool:
        request = None
        try:
            request = (
                SmsSendingBuilder()
                .from_number(mailersend_settings.MAILERSEND_FROM_PHONE)
                .to([f'+{schema.recipient}'])
                .text(schema.body)
                .build()
            )

        except Exception as e:
            logger.error(f'BUILDING REQUEST FAILED, schema: {schema.model_dump()} | Error: {e}')
            return False

        try:
            response = self.client.sms_sending.send(request)
            logger.debug(f'RESPONSE, response: {response}')
            return True
        except Exception as e:
            logger.error(f'SENDING FAILED, schema: {schema.model_dump()} | Error: {e}')
            return False
