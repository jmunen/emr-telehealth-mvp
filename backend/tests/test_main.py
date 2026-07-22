from fastapi.testclient import TestClient

from app.config import settings
from app.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Imara EMR TeleHealth MVP"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_cors_allows_configured_origin():
    origin = settings.frontend_origins_list[0]
    response = client.get("/", headers={"Origin": origin})
    assert response.headers.get("access-control-allow-origin") == origin


def test_cors_rejects_unknown_origin():
    response = client.get("/", headers={"Origin": "https://evil.example.com"})
    assert "access-control-allow-origin" not in response.headers
