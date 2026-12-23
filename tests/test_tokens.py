import jwt
import pytest
import os

from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from app.security.tokens import (
    create_access_token,
    decode_access_token,
    get_jwt_secret
)


TEST_SECRET = "test-only-siging-secret-not-for-production"


@pytest.fixture(autouse=True)
def jwt_test_secret(monkeypatch):
    """
    Provide an isolate signing secret for every test.
    """

    monkeypatch.setenv(
        "JWT_SECRET_KEY",
        TEST_SECRET
    )


def test_get_jwt_secret_missing_env_var():
    """
    Test that get_jwt_secret raises RuntimeError when JWT_SECRET_KEY is not set.
    """

    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(RuntimeError, match="JWT_SECRET_KEY is not configured"):
            get_jwt_secret()


def test_valid_access_token():
    """
    Valid tokens should decode successfully.
    """

    token = create_access_token(administrator_id=1)

    payload = decode_access_token(token)

    assert payload["sub"] == "1"
    assert "exp" in payload


def test_expired_access_token():
    """
    Expired tokens should be rejected.
    """

    payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=1)
    }

    token = jwt.encode(
        payload,
        TEST_SECRET,
        algorithm="HS256"
    )

    with pytest.raises(jwt.ExpiredSignatureError):
        decode_access_token(token)


def test_invalid_signature():
    """
    Tokens signed with an untrusted secret should be rejected.
    """

    payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    token = jwt.encode(
        payload,
        "different-signing-secret-for-testing-only",
        algorithm="HS256"
    )

    with pytest.raises(jwt.InvalidSignatureError):
        decode_access_token(token)


def test_missing_subject():
    """
    Tokens without an administrator identity should be rejected.
    """

    payload = {
        "exp": datetime.now(timezone.utc) + (timedelta(minutes=30))
    }

    token = jwt.encode(
        payload,
        TEST_SECRET,
        algorithm="HS256"
    )

    with pytest.raises(jwt.MissingRequiredClaimError):
        decode_access_token(token)


def test_missing_expiration():
    """
    Tokens without an expiration should be rejected.
    """

    payload = {"sub": "1"}

    token = jwt.encode(
        payload,
        TEST_SECRET,
        algorithm="HS256"        
    )

    with pytest.raises(jwt.MissingRequiredClaimError):
        decode_access_token(token)