from app import app


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Cats vs Dogs!" in response.data


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_vote_endpoint():
    client = app.test_client()
    response = client.post("/vote", json={"vote": "Cats"})
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["votes"]["Cats"] >= 1


def test_metrics_endpoint():
    client = app.test_client()
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"cats_vs_dogs_http_requests_total" in response.data
