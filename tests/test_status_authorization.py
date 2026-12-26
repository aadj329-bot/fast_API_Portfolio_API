from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_status_unauthorized():
    """
    POST without authorization should return 401.
    """

    response = client.post(
        "/status",
        json={
            "name": "Unauthorized Status"
        }
    )

    assert response.status_code == 401


def test_update_status_unautorized():
    """
    PUT without authorization should return 401.
    """

    response = client.put(
        "/status/TestStatus",
        json={
            "name": "Unauthorized Status"
        }
    )

    assert response.status_code == 401


def test_get_status_public():
    """
    GET should remain publicly accessible.
    """

    response = client.get("/status/all")

    assert response.status_code == 200

