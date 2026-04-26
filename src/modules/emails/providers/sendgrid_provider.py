from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To

from loguru import logger
from core.settings import settings
from core.settings import sendgrid_settings

from modules.emails.providers.base_provider import BaseProvider


class SendgridProvider(BaseProvider):
    # DOCS:     https://pypi.org/project/sendgrid/
    # REQUIRED: credentials -> base.settings.SendgridSettings

    def __init__(self):
        self.service: str = 'Sendgrid provider'
        self.client: SendGridAPIClient = SendGridAPIClient(api_key=sendgrid_settings.SENDGRID_KEY)

    #
    async def send_message(self, message) -> bool:
        o: str = f'{self.service} | send_message'

        message: Mail = Mail(
            from_email=Email(sendgrid_settings.SENDGRID_FROM, settings.PROJECT_NAME),
            to_emails=To(message.recipient_email),
            subject=message.subject,
            html_content=message.body_html,
        )

        response = self.client.send(message)
        logger.debug(f'{o} | response:{response}')

        if response.status_code == 202:
            return True
        else:
            return False
