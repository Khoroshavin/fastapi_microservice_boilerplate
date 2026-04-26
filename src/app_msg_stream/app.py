from faststream.asgi import AsgiFastStream
from faststream.specification import AsyncAPI, Tag


from core.settings import settings

from app_msg_stream.brokers.user.user_rabbit_broker import user_rabbit_broker
from app_msg_stream.brokers.user.user_kafka_broker import user_kafka_broker


kafka_app: AsgiFastStream = AsgiFastStream(
    user_kafka_broker,
    specification=AsyncAPI(
        title='MSG_STREAM - Kafka Part',
        version='0.1.0',
        description='Kafka consumers / producers',
        tags=[
            Tag(
                name=f'{settings.ENVIRONMENT} ENVIRONMENT',
                description=f'This is {settings.ENVIRONMENT} ENVIRONMENT',
            )
        ],
    ),
)

rabbit_app: AsgiFastStream = AsgiFastStream(
    user_rabbit_broker,
    specification=AsyncAPI(
        title='MSG_STREAM - RabbitMQ Part',
        version='0.1.0',
        description='RabbitMQ consumers / producers',
        tags=[
            Tag(
                name=f'{settings.ENVIRONMENT} ENVIRONMENT',
                description=f'This is {settings.ENVIRONMENT} ENVIRONMENT',
            )
        ],
    ),
)
