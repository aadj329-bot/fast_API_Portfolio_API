from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Administrator


def get_administrator_by_username(db: Session, username: str) -> Administrator | None:
    """Retrieve an administrator by username."""

    statement = select(Administrator).where(Administrator.username == username)

    return db.scalar(statement)