import pytest
from services.user.api import UserAPI

@pytest.fixture(scope="class")
def created_user():
    api = UserAPI()
    payload = api.payloads.create_user()
    api.create_user(payload)
    return payload

