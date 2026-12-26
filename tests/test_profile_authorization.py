from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_profile_unauthorized():
    """
    POST without authorization should return 401.
    """

    response = client.post(
        "/profile",
        json={
            "name": "Unautherized Profile"
        }
    )

    assert response.status_code == 401


def test_update_profile_unauthorized():
    """
    PUT without authorization should return 401.
    """

    response = client.put(
        "/profile/profile_username",
        json={
            "name": "Unauthorized Profile"
        }
    )

    assert response.status_code == 401


def test_get_profile_public(client, test_profile):
    """
    GET should remain publicly accessible.
    """

    response = client.get(f"/profile/{test_profile.username}")

    assert response.status_code == 200

