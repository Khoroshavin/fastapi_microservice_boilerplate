import warnings

from faststream import AckPolicy
from faststream.rabbit import RabbitBroker, RabbitMessage

from loguru import logger
from core.settings import user_rabbit_settings

from app_msg_stream.queues.user import user_queues
from app_msg_stream.dto.user import user_messaging_dto

from domains.users.services.user_messaging_service import UserMessagingService


user_rabbit_broker: RabbitBroker = RabbitBroker(
    user_rabbit_settings.DSN,
)


class UserRabbitConsumer:
    @staticmethod
    @user_rabbit_broker.subscriber(
        user_queues.USER_CREATE_QUEUE,
        ack_policy=AckPolicy.MANUAL,
    )
    async def consume_user_create(
        payload: user_messaging_dto.UserCreateDTO,
        msg: RabbitMessage,
    ) -> None:
        logger.debug('UserRabbitConsumer | consume_user_create | STARTED')

        is_success: bool = await UserMessagingService().create_user_in(payload)

        if is_success:
            await msg.ack()
        else:
            await msg.nack(requeue=True)


class UserRabbitProducer:
    """
    used for documentation purposes only.
    real usage for app_api is /src/app_msg_stream/routers/user/user_rabbit_router.py
    """

    @staticmethod
    @user_rabbit_broker.publisher(user_queues.USER_CREATE_QUEUE)
    async def publish_user_create(payload: user_messaging_dto.UserCreateDTO) -> user_messaging_dto.UserCreateDTO:
        warnings.warn(
            'used for documentation purposes only.'
            'real usage for app_api is /src/app_msg_stream/routers/user/user_rabbit_router.py',
            category=DeprecationWarning,
            stacklevel=2,
        )
        return payload
