from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health_has_policy_chunks():
 r=client.get("/health");assert r.status_code==200 and r.json()["knowledge_chunks"]>0
def test_unmatched_question_escalates():
 r=client.post("/api/chat",json={"question":"What is the weather tomorrow?"})
 assert r.status_code==200 and r.json()["escalated"] is True