from unittest.mock import patch
from fastapi.testclient import TestClient
from types import SimpleNamespace

from app.main import app
from app.security.tokens import decode_access_token


client = TestClient(app)


def test_login_invalid_credentials():

    with patch(
        "app.routes.authenti.authenticate_administrator",
        return_value=None

    ):
        
        response = client.post(
            "/auth/login",
            data={
                "username": "invalid_admin",
                "password": "wrong_password"
            }
        )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


def test_login_valid_credentials(monkeypatch):
    """
    Valid administrator credentials should return a JWT.
    """

    monkeypatch.setenv(
        "JWT_SECRET_KEY",
        "test-only-jwt-signing-secret-for-authentication"
    )

    mock_administrator = SimpleNamespace(
        id=1,
        username="admin",
        is_active=True
    )

    with patch(
        "app.routes.authenti.authenticate_administrator",
        return_value=mock_administrator
    ):
        
        response = client.post(
            "/auth/login",
            data={
                "username": "invalid_admin",
                "password": "test_password"
            }
        )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["token_type"] == "bearer"
    assert "access_token" in response_data

    payload = decode_access_token(
        response_data["access_token"]
    )

    assert payload["sub"] == "1"
