from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_interface_is_served():
    response = client.get("/")

    assert response.status_code == 200
    assert "MyJobAssistant" in response.text
    assert "Upload Resume" in response.text
