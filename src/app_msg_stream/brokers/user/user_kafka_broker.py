# import ssl
import warnings

from faststream import AckPolicy
from faststream.kafka import KafkaBroker, KafkaMessage
# from faststream.security import SASLScram512

from loguru import logger
from core.settings import user_kafka_settings

from app_msg_stream.topics.user.user_topics import UserTopics
from app_msg_stream.dto.user import user_messaging_dto

from domains.users.services.user_messaging_service import UserMessagingService


# ssl_context: ssl.SSLContext = ssl.create_default_context()

# ssl_context.load_cert_chain(
#     certfile=f'{customer_kafka_settings.CREDENTIALS_PATH}/cert.pem',
#     keyfile=f'{customer_kafka_settings.CREDENTIALS_PATH}/key.pem'
# )

# ssl_context.load_verify_locations(
#     cafile=f'{customer_kafka_settings.CREDENTIALS_PATH}cert.pem'
# )

# ssl_context.check_hostname = False
# ssl_context.verify_mode = ssl.CERT_NONE


# security: SASLScram512 = SASLScram512(
#     username=user_kafka_settings.KAFKA_USERNAME,
#     password=user_kafka_settings.KAFKA_PASSWORD,
#     ssl_context=ssl_context,
# )


user_kafka_broker: KafkaBroker = KafkaBroker(
    bootstrap_servers=user_kafka_settings.DSN,
    # security=security,
)


class UserKafkaConsumer:
    @staticmethod
    @user_kafka_broker.subscriber(
        UserTopics.USER_CREATE,
        auto_offset_reset='latest',
        ack_policy=AckPolicy.MANUAL,
        group_id='service_1',
    )
    async def consume_user_create(
        payload: user_messaging_dto.UserCreateDTO,
        msg: KafkaMessage,
    ) -> None:
        logger.debug(f'UserKafkaConsumer | user_create | INPUT DATA payload: {payload}')

        is_success: bool = await UserMessagingService().create_user_in(payload)

        if is_success:
            await msg.ack()
            logger.debug(f'ACK | payload: {payload}')
        else:
            await msg.nack()
            logger.warning(f'NACK | payload: {payload}')


class UserKafkaProducer:
    """
    used for documentation purposes only.
    real usage for app_api is /src/app_msg_stream/routers/user/user_kafka_router.py
    """

    @staticmethod
    @user_kafka_broker.publisher(UserTopics.USER_CREATE)
    async def publish_user_create(payload: user_messaging_dto.UserCreateDTO) -> user_messaging_dto.UserCreateDTO:
        warnings.warn(
            'used for documentation purposes only.'
            'real usage for app_api is /src/app_msg_stream/routers/user/user_rabbit_router.py',
            category=DeprecationWarning,
            stacklevel=2,
        )
        return payload
