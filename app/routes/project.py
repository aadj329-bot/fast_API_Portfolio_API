from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from app.schemas import ProjectCreateModel, ProjectResponseModel, ProjectUpdateModel
from app.services import project_service
from app.security.dependencies import get_current_administrator
from core.database import get_db


router = APIRouter(prefix="/projects")


@router.post(
        "", 
        response_model=ProjectResponseModel, 
        status_code=status.HTTP_201_CREATED,
        dependencies=[Depends(get_current_administrator)]
    )
def create_project(project: ProjectCreateModel, db: Session = Depends(get_db)):
    """Create a new project."""
    return project_service.create_project(db=db, project=project)


@router.get("/{project_name}", response_model=ProjectResponseModel)
def get_project_by_name(project_name: str, db: Session = Depends(get_db)):
    """Get a project by name."""
    return project_service.get_project_by_name(db=db, project_name=project_name) 


@router.get("", response_model=list[ProjectResponseModel])
def projects(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all projects."""
    return project_service.get_projects(db=db, skip=skip, limit=limit)


@router.put(
        "/{project_name}", 
        response_model=ProjectResponseModel,
        dependencies=[Depends(get_current_administrator)]
    )
def update_project_by_name(project_name: str, project: ProjectUpdateModel, db: Session = Depends(get_db)):
    """Update a project by name."""
    return project_service.update_project(db=db, project_name=project_name, project=project)


@router.delete(
        "/{project_name}",
        dependencies=[Depends(get_current_administrator)]
     )
def delete_project_by_name(project_name: str, db: Session = Depends(get_db)):
    """Delete a project by name."""
    project_service.delete_project(db=db, project_name=project_name)
    return{"message": "Project deleted successfully"}
        