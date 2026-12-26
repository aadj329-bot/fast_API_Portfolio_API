from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_project_unauthorized():
    """
    POST without authorization should return 401.
    """

    response = client.post(
        "/projects",
        json={
            "name": "Unauthorized Project"
        }
    )

    assert response.status_code == 401


def test_update_project_unauthorized():
    """
    PUT without authorization should return 401.
    """

    response = client.put(
        "/projects/TestProject",
        json={
            "name": "Unauthorized Update"
        }
    )

    assert response.status_code == 401


def test_get_project_public():
    """
    GET should remain publicly accessible.
    """

    response = client.get("/projects")

    assert response.status_code == 200

