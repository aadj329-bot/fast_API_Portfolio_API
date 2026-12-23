import pytest
from types import SimpleNamespace
from unittest.mock import MagicMock
from fastapi import HTTPException

from app.models import Administrator
from app.security.tokens import create_access_token
from app.security.dependencies import get_current_administrator


def test_get_current_administrator_valid_token(monkeypatch):
    """
    A valid JWT belonging to an active administrator shoule return the administrator.
    """

    monkeypatch.setenv(
        "JWT_SECRET_KEY",
        "test-only-jwt-signing-secret-for-dependencies"
    )

    mock_db = MagicMock()

    mock_administrator = SimpleNamespace(
        id=1,
        username="admin",
        is_active=True
    )

    mock_db.get.return_value = mock_administrator

    token = create_access_token(administrator_id=1)

    result = get_current_administrator(
        token=token,
        db=mock_db
    )

    assert result is mock_administrator

    mock_db.get.assert_called_once_with(
        Administrator,
        1
    )


def test_invalid_token():
    """
    Invalid JWT should raise HTTP 401.
    """

    mock_db = MagicMock()

    with pytest.raises(HTTPException) as exc_info:
        get_current_administrator(
            token="invalid.jwt.token",
            db=mock_db
        )

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Could not validate credentials"

    mock_db.get.assert_not_called()


def test_administrator_not_found(monkeypatch):
    """
    Valid JWT referencing nonexistent administrator should raise HTTP 401.
    """

    monkeypatch.setenv(
        "JWT_SECRET_KEY",
        "test-only-jwt-signing-secret-for-dependencies"
    )

    mock_db = MagicMock()
    
    mock_db.get.return_value = None

    token = create_access_token(administrator_id=999)

    with pytest.raises(HTTPException) as exc_info:
        get_current_administrator(
            token=token,
            db=mock_db
        )

    assert exc_info.value.status_code == 401


def test_inactive_administrator(monkeypatch):
    """
    Inactive administrator should be rejected.
    """

    monkeypatch.setenv(
        "JWT_SECRET_KEY",
        "test-only-jwt-signing-secret-for-dependences"
    )

    mock_db = MagicMock()

    mock_administrator = SimpleNamespace(
        id=1,
        username="admin",
        is_active=False
    )

    mock_db.get.return_value = mock_administrator

    token = create_access_token(administrator_id=1)

    with pytest.raises(HTTPException) as exc_info:
        get_current_administrator(
            token=token,
            db=mock_db
        )

    assert exc_info.value.status_code == 401