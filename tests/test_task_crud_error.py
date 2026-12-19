import pytest

from unittest.mock import MagicMock
from sqlalchemy.exc import SQLAlchemyError

from app.crud import task_crud
from app.schemas import TaskCreateModel, TaskUpdateModel


def test_create_task_rollback():
    """
    Verify rollback occurs when task creation fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create valid task data
    task = TaskCreateModel(
        id=1,
        title="test",
        description="test description"
    )

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError):
        task_crud.create_task(db=mock_db, task=task)

    # Verify the database session was rolled back
    mock_db.rollback.assert_called_once()


def test_update_task_rollback():
    """
    Verify rollback occurs when updating a task.
    """

    mock_db = MagicMock()

    # Simulate an existing task
    mock_task = MagicMock()
    mock_task.id = 1

    # Return the existing task from the database query
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create update data
    task_update = TaskUpdateModel(title=("Update Testing"))

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        task_crud.update_task_by_title(
            db=mock_db,
            task_title="test",
            task_update=task_update
        )

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()


def test_delete_task_rollback():
    """
    Verify rollback occurs when deleting a project fails.
    """

    # Create mock database session
    mock_db = MagicMock()

    # Simulate an existing task
    mock_task = MagicMock()
    mock_task.title = "Test Task"

    # Return the existing task from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_task

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        task_crud.delete_task_by_title(
            db=mock_db,
            task_title="Test Task"
        )

    # Verify the correct task was deleted
    mock_db.delete.assert_called_once()

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()

