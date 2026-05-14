from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_summary_groups_known_people_only():
    payload = {
        "activity": [
            {"repo": "api-gateway", "actor": "junhyeok-park", "kind": "commit", "title": "Add health check"},
            {"repo": "frontend-v3", "actor": "someone-else", "kind": "commit", "title": "Ignore me"},
        ]
    }
    data = client.post("/standup/summary", json=payload).json()
    j = next(person for person in data["people"] if person["username"] == "junhyeok-park")
    assert "api-gateway" in j["worked_on"][0]
    assert "performance ranking" in data["caveat"]
