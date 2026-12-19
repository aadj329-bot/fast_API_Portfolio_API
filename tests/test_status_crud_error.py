import pytest

from unittest.mock import MagicMock
from sqlalchemy.exc import SQLAlchemyError

from app.crud import status_crud
from app.schemas import StatusCreateModel, StatusUpdateModel


def test_create_status_rollback():
    """
    Verify rollback occurs when status creation fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate a database session
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create valid status data
    status = StatusCreateModel(
        current_projects = "Testing Status",
        learning = "API Testing",
        goals=[
            "Improve test coverage",
            "Become a backend developer :)"
        ]
    )
    
    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError):
        status_crud.create_status(db=mock_db, status=status)

    # Verify the database session was rolled back
    mock_db.rollback.assert_called_once()


def test_update_status_rollback():
    """
    Verify rollback occurs when updating a status fails.
    """

    # Create a mock database session
    mock_db = MagicMock()

    # Simulate an existing status
    mock_status = MagicMock()
    mock_status.id = 1

    # Return the existing status from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_status

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Create update data
    status_update = StatusUpdateModel(
        learning="Advanced API Testing"
    )

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        status_crud.update_status_by_id(
            db=mock_db,
            status_id=1,
            status=status_update
        )

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()


def test_delete_status_rollback():
    """
    Verify rollback occurs when deleting a status fails.
    """

    # Create mock database session
    mock_db = MagicMock()

    # Simulate an existing status
    mock_status = MagicMock()
    mock_status.id = 1

    # Return the existing status from the database query
    mock_db.query.return_value.filter.return_value.first.return_value = mock_status

    # Simulate a database commit failure
    mock_db.commit.side_effect = SQLAlchemyError("Database failure")

    # Verify the exception propagates
    with pytest.raises(SQLAlchemyError, match="Database failure"):
        status_crud.delete_status_by_id(
            db=mock_db,
            status_id=1
        )

    # Verify the correct status was deleted
    mock_db.delete.assert_called_once()

    # Verify rollback occurred
    mock_db.rollback.assert_called_once()
    mock_db.commit.assert_called_once()
