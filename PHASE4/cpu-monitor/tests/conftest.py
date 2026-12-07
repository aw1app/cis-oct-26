import pytest
from fastapi.testclient import TestClient
from app.main import app, get_db

@pytest.fixture
def cpu_value():
    return 85

@pytest.fixture
def test_db():
    return [{"name": "RTR-101", "cpu": 85}]

@pytest.fixture
def client(test_db):
    def override_db():
        yield test_db
    app.dependency_overrides[get_db] = override_db
    try:
        with TestClient(app) as c:
            yield c
    finally:
        app.dependency_overrides.pop(get_db, None)

@pytest.fixture
def admin_credentials():
    return {"username": "admin", "password": "secret"}

@pytest.fixture
def admin_client(client, admin_credentials):
    login = client.post("/auth/login", json=admin_credentials)
    token = login.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client

@pytest.fixture
def viewer_client(client):
    login = client.post("/auth/login", json={"username": "viewer", "password": "secret"})
    token = login.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client

@pytest.fixture
def valid_device():
    return {"name": "SW-202", "cpu": 45}


@pytest.fixture
def threshold_cpu_value():
    return 80