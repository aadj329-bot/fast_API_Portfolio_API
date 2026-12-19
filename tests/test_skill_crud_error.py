import pytest

from unittest.mock import MagicMock
from sqlalchemy.exc import SQLAlchemyError

from app.crud import skill_crud
from app.schemas import SkillCreateModel, SkillUpdateModel


def test_create_skill_rollback():
    """
    Verify rollback occurs when skill creation fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simluate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create valid skill data
    skill = SkillCreateModel(
        name="Test Skill",
        category="Test Category"
    )
   
    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError):
        skill_crud.create_skill(db=mock_db, skill=skill)
   
    # Verify the database session was rolled back
    mock_db.rollback.assert_called_once()


def test_update_skill_rollback():
    """
    Verify rollback occurs when updating a skill.
    """

    # Create mock database session
    mock_db = MagicMock()

    # Simulate an existing skill
    mock_skill = MagicMock()
    mock_skill.name = "Original Skill"

    # Return the existing skill from the database query
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create update data
    skill_update = SkillUpdateModel(name="Update Project")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        skill_crud.update_skill_by_name(
            db=mock_db,
            skill_name="Original Skill",
            skill=skill_update
            )
    
    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()


def test_delete_skill_rollback():
    """
    Verify rollback occurs when deleting a skill fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate an existing skill
    mock_skill = MagicMock()
    mock_skill.name = "Test Skill"

    # Return the existing skill from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_skill

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        skill_crud.delete_skill_by_name(
            db=mock_db,
            skill_name="Test Skill"
        )

    # Verify the correct project was deleted
    mock_db.delete.assert_called_once()

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()

    