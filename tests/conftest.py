from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient
import pytest

from app.main import app
from core.database import Base, get_db


SQLALCHEMY_DATABASE_URL = "sqlite://"


engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


@pytest.fixture
def test_profile():
    db = TestingSessionLocal()

    profile = Profile(
        username="testuser",
        full_name="Test User",
        bio="Test biography",
        location="Michigan",
        github_url="https://github.com.testuser",
        primary_language=["Python"],
        secondary_language=["JavaScript"],
        current_focus="Backend Development",
        learning_path="Self-taught",
        projects_count=1
    )

    try:
        db.add(profile)
        db.commit()
        db.refresh(profile)

        yield profile
    finally:
        db.delete(profile)
        db.commit()
        db.close()


Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


from app.models import Profile, Project, Skill, Status, Task


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client




