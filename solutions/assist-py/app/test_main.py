from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "personal-assistant"
    assert data["owner"] if "owner" in data else "vychik" in data["message"]


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_me():
    response = client.get("/me")
    assert response.status_code == 200
    assert "owner" in response.json()


def test_weather():
    response = client.get("/weather/moscow")
    assert response.status_code == 200
    data = response.json()
    assert data["city"] == "Moscow"
    assert "temperature_c" in data
