import pytest
import httpx
from app_api.app import app


@pytest.fixture()
async def async_client():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='http://testserver') as client:
        yield client
