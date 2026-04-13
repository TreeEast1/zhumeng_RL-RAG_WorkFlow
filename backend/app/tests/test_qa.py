from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_qa_requires_clarification_for_missing_slots() -> None:
    response = client.post("/qa/ask", json={"question": "北京大学强基入围线多少？"})
    data = response.json()
    assert response.status_code == 200
    assert data["clarification_needed"] is True
    assert "年份" in data["clarification_question"]


def test_qa_returns_structured_answer() -> None:
    response = client.post("/qa/ask", json={"question": "浙江 2025 北京大学强基入围线是什么分数类型？"})
    data = response.json()
    assert response.status_code == 200
    assert data["clarification_needed"] is False
    assert "weighted_entry" in data["answer"]
