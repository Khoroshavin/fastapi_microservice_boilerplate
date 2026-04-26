from mailersend import MailerSendClient, EmailBuilder

from core.settings import settings
from core.settings import mailersend_settings
from loguru import logger

from modules.emails.providers.base_provider import BaseProvider
from modules.emails.schemas.messages import EmailMessageDTO


class MailersendProvider(BaseProvider):
    # DOCS:     https://github.com/mailersend/mailersend-python
    # REQUIRED: credentials -> base.settings.MailersendSettings

    #
    def __init__(self):
        self.service: str = 'Mailersend provider'
        self.client: MailerSendClient = MailerSendClient(api_key=mailersend_settings.MAILERSEND_API_KEY)

    #
    async def send_message(self, schema: EmailMessageDTO):
        o: str = f'{self.service} | send_message'

        request = None
        try:
            request = (
                EmailBuilder()
                .from_email(mailersend_settings.MAILERSEND_FROM_EMAIL, settings.PROJECT_NAME)
                .to_many([{'email': schema.recipient_email, 'name': schema.recipient_name or schema.recipient_email}])
                .subject(schema.subject)
                .html(schema.body_html)
                .text(schema.body_text)
                .build()
            )
        except Exception as e:
            logger.error(f'{o} | BUILDING REQUEST FAILED schema: {schema.model_dump()}, Error: {e}')
            return False

        try:
            response = self.client.emails.send(request)
            logger.debug(f'{o} | RESPONSE: {response}')
            return True
        except Exception as e:
            logger.error(f'{o} | Email sending failed, Error: {e}')
            return False
