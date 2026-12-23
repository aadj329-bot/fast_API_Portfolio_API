import jwt

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.models import Administrator
from app.security.tokens import decode_access_token
from core.database import get_db


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_administrator(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
) -> Administrator:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = decode_access_token(token)
        administrator_id = int(payload["sub"])

    except (jwt.InvalidTokenError, ValueError, TypeError, KeyError):
        raise credentials_exception

    administrator = db.get(Administrator, administrator_id)

    if administrator is None or not administrator.is_active:
        raise credentials_exception

    return administrator