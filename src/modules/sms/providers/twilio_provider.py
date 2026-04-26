from core.settings import twilio_settings

from loguru import logger

from twilio.rest import Client
from twilio.http.async_http_client import AsyncTwilioHttpClient

from modules.sms.providers.base_provider import BaseProvider
from modules.sms.schemas.messages import SmsMessage


class TwilioProvider(BaseProvider):
    # DOCS:     https://www.twilio.com/docs/libraries/python
    # REQUIRED: credentials -> base.settings.TwilioSettings

    def __init__(self):
        self.service: str = 'Twilio provider'
        self.http_client: AsyncTwilioHttpClient = AsyncTwilioHttpClient()
        self.client: Client = Client(
            twilio_settings.TWILIO_ACCOUNT_SID,
            twilio_settings.TWILIO_AUTH_TOKEN,
            http_client=self.http_client,
        )

    async def send_message(self, schema: SmsMessage) -> bool:
        try:
            response = await self.client.messages.create_async(
                to=schema.recipient,
                body=schema.body,
                from_=twilio_settings.TWILIO_NUMBER_FROM,
            )
            logger.debug(f'{self.service} | Response: {response}')
            return True

        except Exception as e:
            logger.error(f'SENDING FAILED, schema: {schema.model_dump()}, Error: {e}')
            return False
