import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["DEBUG"] = False
    with app.test_client() as client:
        yield client


def test_index_endpoint(client):
    response = client.get("/", headers={"User-Agent": "pytest-client/1.0"})
    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()
    expected_keys = {"service", "system", "runtime", "request", "endpoints"}
    assert expected_keys.issubset(data.keys())

    assert data["service"]["name"] == "devops-info-service"
    assert data["service"]["framework"] == "Flask"
    assert isinstance(data["system"]["cpu_count"], int)
    assert isinstance(data["runtime"]["uptime_seconds"], int)
    assert data["runtime"]["timezone"] == "UTC"
    assert data["request"]["user_agent"] == "pytest-client/1.0"
    assert data["request"]["path"] == "/"


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert isinstance(data["uptime_seconds"], int)


def test_not_found_returns_json(client):
    response = client.get("/nonexistent-route")
    assert response.status_code == 404
    assert response.is_json

    data = response.get_json()
    assert data["error"] == "Not Found"
    assert data["status"] == 404
    assert data["path"] == "/nonexistent-route"
