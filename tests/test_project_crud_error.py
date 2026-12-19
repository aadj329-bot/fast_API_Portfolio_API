import pytest

from unittest.mock import MagicMock
from sqlalchemy.exc import SQLAlchemyError

from app.crud import project_crud
from app.schemas import ProjectCreateModel, ProjectUpdateModel


def test_create_project_rollback():
    """
    Verify rollback occurs when project creation fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create valid project data
    project = ProjectCreateModel(
        name="Test Project",
        description="Test description",
        language="Python",
        url="https://github.com/example",
        visibility="public"
    )

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError):
        project_crud.create_project(db=mock_db, project=project)

    # Verify the database session was rolled back
    mock_db.rollback.assert_called_once()


def test_update_project_rollback():
    """
    Verify rollback occurs when updating a project fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate an existing project
    mock_project = MagicMock()
    mock_project.name = "Original Project"

    # Return the existing project from the database query
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create update data
    project_update = ProjectUpdateModel(name="Updated Project")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        project_crud.update_project_by_name(
            db=mock_db,
            project_name="Original Project",
            project=project_update
            )

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()


def test_delete_project_rollback():
    """
    Verify rollback occurs when deleting a project fails.
    """

    # Creat a mock database session
    mock_db = MagicMock()

    # Simulate an existing project
    mock_project = MagicMock()
    mock_project.name = "Test Project"

    # Return the existing project from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_project

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")
    
    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        project_crud.delete_project_by_name(
            db=mock_db,
            project_name="Test Project"
        )

    # Verify the correct project was deleted
    mock_db.delete.assert_called_once()

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()