from sqlalchemy import Column, Integer, String, Boolean

from core.database import Base


class Administrator(Base):
    """
    Database model for administrator authentication.
    """

    __tablename__ = "administrators"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
 