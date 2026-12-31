from api import app


def test_health_check():
    client = app.test_client()
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["message"] == "Employee Payroll API is running"


def test_invalid_method():
    client = app.test_client()
    response = client.post("/api/health")

    assert response.status_code == 405


def test_invalid_endpoint():
    client = app.test_client()
    response = client.get("/api/invalid")

    assert response.status_code == 404