import pytest
from unittest.mock import patch, AsyncMock


@pytest.fixture
def mock_tasks_send_verification_email():
    with patch('domains.users.services.user_api_service.tasks.send_verification_email', new_callable=AsyncMock) as m:
        yield m


@pytest.fixture
def mock_tasks_send_forgot_password_email():
    with patch(
        'domains.users.services.user_api_password_service.tasks.send_forgot_password_email', new_callable=AsyncMock
    ) as m:
        yield m
