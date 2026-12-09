from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from core.database import Base

 
class Skill(Base):
    """Database model for skill."""
    __tablename__ = "skill"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, index=True, nullable=False)
    name = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), nullable=False)