from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_questions():
    response = client.get("/questions")
    assert response.status_code == 200
    body = response.json()
    assert "total" in body
    assert body["total"] >= 1


def test_random_question():
    response = client.get("/questions/random")
    assert response.status_code == 200
    body = response.json()
    assert "tema" in body
    assert "enunciado" in body