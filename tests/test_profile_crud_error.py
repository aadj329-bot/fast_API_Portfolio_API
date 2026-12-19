import pytest

from unittest.mock import MagicMock
from sqlalchemy.exc import SQLAlchemyError

from app.crud import profile_crud
from app.schemas import ProfileCreateModel, ProfileUpdateModel


def test_create_profile_rollback():
    """
    Verify rollback occurs when profile creation fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create valid profile data
    profile = ProfileCreateModel(
        username = "Tester",
        full_name= "Aaron Johnson",
        bio = "Very deep",
        location = "Michigan",
        github_url = "https://github.com/aadj329-bot",
        primary_language = ["Python"],
        secondary_language = ["SQL"],
        current_focus = "Testing",
        learning_path = "Learning by doing",
        projects_count = 5
    )

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError):
        profile_crud.create_profile(db=mock_db, profile=profile)

    # Verify the database session was rolled back
    mock_db.rollback.assert_called_once()


def test_update_profile_rollback():
    """
    Verify rollback occurs when profile update fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate an existing profile
    mock_profile = MagicMock()
    mock_profile.username = "Original Profile"

    # Return the existing profile from the database query
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create update data
    profile_update = ProfileUpdateModel(username="Updated Profile")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        profile_crud.update_profile_by_username(
            db=mock_db,
            profile_username="Original Profile",
            profile=profile_update
        )

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()


def test_delete_profile_rollback():
    """
    Verify rollback occurs when profile delete fails.
    """

    # Create mock database session
    mock_db = MagicMock()

    # Simulate an existing profile
    mock_profile = MagicMock()
    mock_profile.username = "Test Profile"

    # Return the existing profile from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_profile

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Verify the exception propagates 
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        profile_crud.delete_profile_by_username(
            db=mock_db,
            profile_username="Test Profile"
        )

    # Verify the correct profile was deleted
    mock_db.delete.assert_called_once()

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()