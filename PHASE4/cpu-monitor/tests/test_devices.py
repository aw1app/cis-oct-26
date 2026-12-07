import pytest

@pytest.fixture
def device():
    return {"name": "RTR-101", "cpu": 85}

def test_device_name(device):
    assert device["name"] == "RTR-101"

def test_device_cpu(device):
    assert device["cpu"] == 85

def test_list_devices(client, admin_credentials):
    login = client.post("/auth/login", json=admin_credentials)
    assert login.status_code == 200
    token = login.json()["access_token"]
    response = client.get("/devices", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200

def test_create(admin_client, valid_device):
    r = admin_client.post("/devices", json=valid_device)
    assert r.status_code == 201

def test_invalid(admin_client):
    r = admin_client.post("/devices", json={})
    assert r.status_code == 422