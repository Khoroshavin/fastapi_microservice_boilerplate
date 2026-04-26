from enum import StrEnum

from faststream.rabbit import RabbitQueue


class UserQueues(StrEnum):
    USER_CREATE = 'user.create'


USER_CREATE_QUEUE: RabbitQueue = RabbitQueue(
    name=UserQueues.USER_CREATE,
    durable=True,
    auto_delete=False,
)
