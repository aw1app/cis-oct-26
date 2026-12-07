def test_missing_token(client):
    assert client.get("/devices").status_code == 401

def test_viewer_cannot_create(viewer_client, valid_device):
    r = viewer_client.post("/devices", json=valid_device)
    assert r.status_code == 403