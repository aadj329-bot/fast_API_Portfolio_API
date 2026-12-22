from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Administrator
from app.crud.administrator_crud import get_administrator_by_username
from app.security.passwords import hash_password


def test_get_existing_administrator():
    engine = create_engine("sqlite:///:memory:")

    Administrator.__table__.create(engine)

    with Session(engine) as db:
        admin = Administrator(
            username="test_admin",
            password_hash=hash_password("TestPassword123!"),
            is_active=True
        )

        db.add(admin)
        db.commit()

        result = get_administrator_by_username(db, "test_admin")

        assert result is not None
        assert result.username == "test_admin"


def test_get_nonexistent_administrator():
    engine = create_engine("sqlite:///:memory:")

    Administrator.__table__.create(engine)

    with Session(engine) as db:
        result = get_administrator_by_username(db, "unknown_admin")

    assert result is None