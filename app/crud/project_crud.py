from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.models import project_model as models
from app.schemas import ProjectCreateModel, ProjectUpdateModel


def create_project(db: Session, project: ProjectCreateModel) -> models.Project:
    """Create a new project."""
    db_project = models.Project(**project.model_dump(mode="json"))

    try:
        db.add(db_project)
        db.commit()
        db.refresh(db_project)
    
    except SQLAlchemyError:
        db.rollback()
        raise

    return db_project 


def get_project_by_name(db: Session, project_name: str) -> models.Project | None:
    """Retrieve project by name."""
    return db.query(models.Project).filter(models.Project.name == project_name).first()


def get_projects(db: Session, skip: int = 0, limit: int = 100) -> list[models.Project]:
    """Retrieve a list of projects"""
    return db.query(models.Project).offset(skip).limit(limit).all()


def update_project_by_name(db: Session, project_name: str, project: ProjectUpdateModel) -> models.Project | None:
    """Update a project by name."""
    db_project = get_project_by_name(db, project_name)

    if db_project is None:
        return None

    update_data = project.model_dump(exclude_unset=True, mode='json')

    for field, value in update_data.items():
        setattr(db_project, field, value)

    try:
        db.commit()
        db.refresh(db_project)
    
    except SQLAlchemyError:
        db.rollback()
        raise

    return db_project


def delete_project_by_name(db: Session, project_name: str) -> bool:
    """Delete a project by name."""
    db_project = get_project_by_name(db, project_name)

    if db_project is None:
        return False

    try:
        db.delete(db_project)
        db.commit()
    
    except SQLAlchemyError:
        db.rollback()
        raise

    return True


