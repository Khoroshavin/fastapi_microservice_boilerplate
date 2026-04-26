import pytest
from fastapi_babel.helpers import context_var


@pytest.fixture(autouse=True)
def mock_babel_context():
    token = context_var.set(lambda x: x)
    yield
    context_var.reset(token)
