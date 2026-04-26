import pytest
from httpx import Response

from tests.api.api_client import ApiClient
from tests.api.endpoints import Endpoints


@pytest.mark.anyio
async def test_swagger(async_client):
    expected_status = 200
    response: Response = await ApiClient(async_client).get(
        Endpoints().docs_swagger(),
        expected_status,
    )
    assert response.status_code == expected_status


@pytest.mark.anyio
async def test_redoc(async_client):
    expected_status = 200
    response: Response = await ApiClient(async_client).get(
        Endpoints().docs_redoc(),
        expected_status,
    )
    assert response.status_code == expected_status


@pytest.mark.anyio
async def test_docs_schema(async_client):
    expected_status = 200
    response: Response = await ApiClient(async_client).get(
        Endpoints().docs_schema(),
        expected_status,
    )
    assert response.status_code == expected_status
