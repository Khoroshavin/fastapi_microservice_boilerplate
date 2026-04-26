import pytest
from httpx import Response

from tests.api.api_client import ApiClient
from tests.api.endpoints import Endpoints


@pytest.mark.anyio
async def test_healthcheck(async_client):
    expected_status = 200
    response: Response = await ApiClient(async_client).get(
        url=Endpoints().healthcheck(),
        expected_status=expected_status,
    )
    assert response.status_code == expected_status
