from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities():
    # Arrange / Act
    response = client.get("/activities")
    # Assert
    assert response.status_code == 200
    assert "Chess Club" in response.json()


def test_signup_and_duplicate():
    # Arrange
    email = "newstudent@mergington.edu"
    # Act
    first = client.post("/activities/Chess Club/signup", params={"email": email})
    second = client.post("/activities/Chess Club/signup", params={"email": email})
    # Assert
    assert first.status_code == 200
    assert second.status_code == 400


def test_unregister():
    # Arrange
    email = "removeme@mergington.edu"
    client.post("/activities/Art Club/signup", params={"email": email})
    # Act
    response = client.delete("/activities/Art Club/unregister", params={"email": email})
    # Assert
    assert response.status_code == 200
    assert email not in client.get("/activities").json()["Art Club"]["participants"]


def test_signup_unknown_activity():
    response = client.post("/activities/Nope/signup", params={"email": "a@b.c"})
    assert response.status_code == 404






























