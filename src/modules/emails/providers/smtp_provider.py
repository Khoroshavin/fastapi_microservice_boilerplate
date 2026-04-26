from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType

from core.settings import settings
from core.settings import smtp_settings
from loguru import logger

from modules.emails.providers.base_provider import BaseProvider
from modules.emails.schemas.messages import EmailMessageDTO


class SmtpProvider(BaseProvider):
    # DOCS:     https://pypi.org/project/fastapi-mail/
    # REQUIRED: credentials -> base.settings.SmtpSettings

    def __init__(self):
        self.service: str = 'SMTP provider'
        self.config: ConnectionConfig = ConnectionConfig(
            MAIL_USERNAME=smtp_settings.SMTP_USER,
            MAIL_PASSWORD=smtp_settings.SMTP_PASSWORD,
            MAIL_FROM=smtp_settings.SMTP_FROM,
            MAIL_PORT=smtp_settings.SMTP_PORT,
            MAIL_SERVER=smtp_settings.SMTP_SERVER,
            MAIL_FROM_NAME=settings.PROJECT_NAME,
            MAIL_SSL_TLS=False,
            USE_CREDENTIALS=True,
            MAIL_STARTTLS=True,
            VALIDATE_CERTS=True,
        )
        self.client: FastMail = FastMail(self.config)

    async def send_message(self, message: EmailMessageDTO) -> bool:
        o: str = f'{self.service} | send_message'

        message: MessageSchema = MessageSchema(
            recipients=[message.recipient_email],
            body=message.body_html,
            subject=message.subject,
            subtype=MessageType.html,
        )

        try:
            await self.client.send_message(message)
            return True
        except Exception as e:
            logger.error(f'{o} | FAILED, message: {message}, Error: {e}')
            return False
