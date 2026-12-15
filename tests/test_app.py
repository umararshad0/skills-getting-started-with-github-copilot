from fastapi.testclient import TestClient

from src import app as app_module


def test_get_activities_includes_participants_and_new_activities():
    with TestClient(app_module.app) as client:
        response = client.get("/activities")

    assert response.status_code == 200
    activities = response.json()
    assert "Basketball Team" in activities
    assert activities["Basketball Team"]["participants"] == []
    assert activities["Chess Club"]["participants"] == [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]


def test_signup_rejects_duplicate_participant(monkeypatch):
    participants = ["student@mergington.edu"]
    monkeypatch.setattr(
        app_module,
        "activities",
        {"Chess Club": {"participants": participants}},
    )

    with TestClient(app_module.app) as client:
        response = client.post(
            "/activities/Chess Club/signup",
            params={"email": "student@mergington.edu"},
        )

    assert response.status_code == 400
    assert response.json() == {"detail": "Student is already signed up"}
    assert participants == ["student@mergington.edu"]


def test_signup_adds_new_participant(monkeypatch):
    participants = []
    monkeypatch.setattr(
        app_module,
        "activities",
        {"Chess Club": {"participants": participants}},
    )

    with TestClient(app_module.app) as client:
        response = client.post(
            "/activities/Chess Club/signup",
            params={"email": "student@mergington.edu"},
        )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Signed up student@mergington.edu for Chess Club"
    }
    assert participants == ["student@mergington.edu"]


def test_unregister_removes_participant(monkeypatch):
    participants = ["student@mergington.edu"]
    monkeypatch.setattr(
        app_module,
        "activities",
        {"Chess Club": {"participants": participants}},
    )

    with TestClient(app_module.app) as client:
        response = client.delete(
            "/activities/Chess Club/signup",
            params={"email": "student@mergington.edu"},
        )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Unregistered student@mergington.edu from Chess Club"
    }
    assert participants == []

    with TestClient(app_module.app) as client:
        missing_response = client.delete(
            "/activities/Chess Club/signup",
            params={"email": "student@mergington.edu"},
        )

    assert missing_response.status_code == 404
    assert missing_response.json() == {
        "detail": "Student is not signed up for this activity"
    }
