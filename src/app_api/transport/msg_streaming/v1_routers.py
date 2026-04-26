from app_msg_stream.routers.user.user_rabbit_router import user_rabbit_router
from app_msg_stream.routers.user.user_kafka_router import user_kafka_router


streaming_v1_routers: list = [
    user_rabbit_router,
    user_kafka_router,
]
