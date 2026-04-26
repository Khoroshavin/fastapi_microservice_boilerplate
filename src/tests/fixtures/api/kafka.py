import pytest
from unittest.mock import AsyncMock, patch

from faststream.kafka import TestKafkaBroker
from app_msg_stream.routers.user.user_kafka_router import user_kafka_router


@pytest.fixture
async def mock_kafka():
    async with TestKafkaBroker(user_kafka_router.broker):
        with patch.object(user_kafka_router.broker, 'publish', new_callable=AsyncMock) as m:
            yield m
