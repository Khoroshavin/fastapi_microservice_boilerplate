from faststream.rabbit.fastapi import RabbitRouter

from loguru import logger
from core.settings import user_rabbit_settings

from app_msg_stream.queues.user import user_queues
from app_msg_stream.dto.user import user_messaging_dto


user_rabbit_router: RabbitRouter = RabbitRouter(
    url=user_rabbit_settings.DSN,
    include_in_schema=False,
)


class UserRabbitProducer:
    @staticmethod
    async def publish_user_create(
        payload: user_messaging_dto.UserCreateDTO,
    ) -> user_messaging_dto.UserCreateDTO:
        logger.debug('UserRabbitProducer | publish_user_create | STARTED')
        await user_rabbit_router.broker.publish(
            message=payload.model_dump(),
            queue=user_queues.USER_CREATE_QUEUE,
        )
        return payload
