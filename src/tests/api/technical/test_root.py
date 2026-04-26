import pytest
from httpx import Response

from tests.api.api_client import ApiClient
from tests.api.endpoints import Endpoints


@pytest.mark.anyio
async def test_root(async_client):
    expected_status = 404
    response: Response = await ApiClient(async_client).get(
        url=Endpoints().root(),
        expected_status=expected_status,
    )
    assert response.status_code == expected_status


@pytest.mark.anyio
async def test_root_api(async_client):
    expected_status = 404
    response: Response = await ApiClient(async_client).get(
        Endpoints().root_api(),
        expected_status=expected_status,
    )
    assert response.status_code == expected_status


@pytest.mark.anyio
async def test_root_api_v1(async_client):
    expected_status = 404
    response: Response = await ApiClient(async_client).get(
        url=Endpoints().root_api_v1(),
        expected_status=expected_status,
    )
    assert response.status_code == expected_status
