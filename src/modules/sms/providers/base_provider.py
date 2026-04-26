from abc import ABC, abstractmethod

from modules.sms.schemas.messages import SmsMessage


class BaseProvider(ABC):
    def __init__(self):
        self.service: str = 'BaseProvider'

    @abstractmethod
    async def send_message(self, message: SmsMessage) -> bool: ...
