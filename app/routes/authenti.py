from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from core.database import get_db
from app.services.authentication_service import authenticate_administrator
from app.security.tokens import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
def login_administrator(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Authenticate administrator and return JWT access token.
    """

    administrator = authenticate_administrator(
        db=db,
        username=form_data.username,
        password=form_data.password
    )

    if administrator is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(
        administrator_id=administrator.id
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }