import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models.administrator import Administrator
from app.security.passwords import hash_password
from app.services.authentication_service import authenticate_administrator


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")

    Administrator.__table__.create(engine)

    with Session(engine) as session:
        yield session

    engine.dispose()


def create_test_admin(db, is_active=True):
    admin = Administrator(
        username="test_admin", 
        password_hash=hash_password("TestPassword123!"), 
        is_active=is_active
    )

    db.add(admin)
    db.commit()

    return admin


def test_authenticate_incorrect_password(db):
    create_test_admin(db)

    result = authenticate_administrator(db, "test_admin", "WrongPassword123!")

    assert result is None


def test_authenticate_valid_administrator(db):
    admin = create_test_admin(db)

    result = authenticate_administrator(db, "test_admin", "TestPassword123!")

    assert result is not None
    assert result.id == admin.id


def test_authenticate_unknown_administrator(db):
    result = authenticate_administrator(db, "unknown_admin", "TestPassword123!")

    assert result is None


def test_authenticate_disabled_administrator(db):
    create_test_admin(db, is_active=False)

    result = authenticate_administrator(db, "test_admin", "TestPassword123!")
    
