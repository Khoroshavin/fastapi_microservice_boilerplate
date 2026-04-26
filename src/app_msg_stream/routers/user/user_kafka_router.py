# import ssl
from faststream.kafka.fastapi import KafkaRouter
# from faststream.security import SASLScram512

from loguru import logger
from core.settings import user_kafka_settings

from app_msg_stream.topics.user.user_topics import UserTopics
from app_msg_stream.dto.user import user_messaging_dto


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

user_kafka_router: KafkaRouter = KafkaRouter(
    user_kafka_settings.DSN,
    include_in_schema=False,
    # security=security,
)


class UserKafkaProducer:
    @staticmethod
    async def publish_user_create(payload: user_messaging_dto.UserCreateDTO) -> user_messaging_dto.UserCreateDTO:
        logger.debug(f'UserKafkaProducer user_create | OUTPUT DATA payload: {payload}')
        await user_kafka_router.broker.publish(
            message=payload.model_dump(),
            topic=UserTopics.USER_CREATE,
        )
        return payload
