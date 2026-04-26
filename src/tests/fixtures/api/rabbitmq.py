import pytest
from unittest.mock import AsyncMock, patch

from faststream.rabbit import TestRabbitBroker
from app_msg_stream.routers.user.user_rabbit_router import user_rabbit_router


@pytest.fixture
async def mock_rabbitmq():
    async with TestRabbitBroker(user_rabbit_router.broker):
        with patch.object(user_rabbit_router.broker, 'publish', new_callable=AsyncMock) as m:
            yield m
