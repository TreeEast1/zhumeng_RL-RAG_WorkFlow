from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_validate_raw_score_invalid() -> None:
    response = client.post("/rules/validate-score", json={"score_type": "gaokao_raw", "score": 820})
    data = response.json()
    assert response.status_code == 200
    assert data["valid"] is False


def test_validate_weighted_score_hint() -> None:
    response = client.post("/rules/validate-score", json={"score_type": "weighted_entry", "score": 680})
    data = response.json()
    assert response.status_code == 200
    assert data["valid"] is True
    assert "不是高考裸分" in data["remark"]
