from sqlalchemy.orm import Session

from app.models import Administrator
from app.crud.administrator_crud import get_administrator_by_username
from app.security.passwords import verify_password


def authenticate_administrator(db: Session, username: str, password: str) -> Administrator | None:
    """
    Verify administrator credentials and account status.
    """

    administrator = get_administrator_by_username(db, username)

    if administrator is None:
        return None

    if not administrator.is_active:
        return None

    if not verify_password(password, administrator.password_hash):
        return None

    return administrator