from abc import ABC, abstractmethod

from modules.emails.schemas.messages import EmailMessageDTO


class BaseProvider(ABC):
    def __init__(self):
        self.service: str = 'BaseProvider'

    @abstractmethod
    async def send_message(self, message: EmailMessageDTO) -> bool: ...
