from fastapi.testclient import TestClient

from WeatherAPI.main import app

client = TestClient(app)


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200


def test_swagger():
    response = client.get("/docs")
    assert response.status_code == 200
