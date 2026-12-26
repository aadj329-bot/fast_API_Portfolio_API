from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_skill_unauthorized():
    """
    POST without authorization should return 401.
    """

    response = client.post(
        "/skills",
        json={
            "name": "Unauthorized Skill"
        }
    )

    assert response.status_code == 401


def test_update_skill_unauthorized():
    """
    PUT without authorization should return 401.
    """

    response = client.put(
        "/skills/TestSkills",
        json={
            "name": "Unauthorized Update"
        }
    )

    assert response.status_code == 401


def test_get_skill_public():
    """
    GET should remain publicly accessible.
    """

    response = client.get("/skills")

    assert response.status_code == 200