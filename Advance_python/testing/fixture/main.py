import pytest

@pytest.fixture
def database():
    db = {
        "users": [],
        "transactions": []
    }

    return db