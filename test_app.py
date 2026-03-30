from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_greet_endpoint():
    response = client.get("/greet/Alice")
    assert response.status_code == 200
    assert response.json() == {"greeting": "Hello, Alice!"}


def test_greet_endpoint_with_spaces():
    response = client.get("/greet/Bob%20Smith")
    assert response.status_code == 200
    assert response.json() == {"greeting": "Hello, Bob Smith!"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}