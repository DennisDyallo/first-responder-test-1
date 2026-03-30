import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_returns_200(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_greet_with_name(client):
    response = client.get("/greet?name=Alice")
    assert response.status_code == 200
    assert response.data.decode() == "Hello, Alice!"


def test_greet_defaults_to_world(client):
    response = client.get("/greet")
    assert response.status_code == 200
    assert response.data.decode() == "Hello, World!"
