from fastapi import APIRouter, HTTPException, status
from sqlmodel import select

from models import Project, ProjectCreate
from db import SessionDep

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/getall", status_code=status.HTTP_200_OK)
async def get_projects(session: SessionDep):
    projects = session.exec(select(Project)).all()
    return projects

@router.post("/add", status_code=status.HTTP_201_CREATED, response_model=Project)
async def create_project(project_data: ProjectCreate, session: SessionDep):
    project = Project.model_validate(project_data.model_dump())
    session.add(project)
    session.commit()
    session.refresh(project)
    return project

@router.get("/{project_id}", status_code=status.HTTP_200_OK, response_model=Project)
async def get_project(project_id: int, session: SessionDep):
    project = session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: int, session: SessionDep):
    project = session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    session.delete(project)
    session.commit()
    return {"detail": "Project deleted successfully"}

@router.patch("/{project_id}", status_code=status.HTTP_200_OK, response_model=Project)
async def update_project(project_id: int, project_data: ProjectCreate, session: SessionDep):
    project_db = session.get(Project, project_id)
    if not project_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    
    project_data_dict = project_data.model_dump(exclude_unset=True)
    project_db.sqlmodel_update(project_data_dict)
    session.add(project_db)
    session.commit()
    session.refresh(project_db)
    return project_db
