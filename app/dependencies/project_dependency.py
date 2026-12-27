from typing import Annotated

from fastapi import Depends

from app.db.database import SessionDep
from app.dependencies.permit_dependency import CurrentUserDep
from app.models.project_model import Project
from app.repositories.project_repository import ProjectRepository
from app.services.project_service import ProjectService

# Main Functions

def get_project_service(session: SessionDep):
  project_repo = ProjectRepository(session)

  return ProjectService(project_repo, session)

async def get_verified_project(
  project_id: int,
  client_id: int,
  user_id: CurrentUserDep,
  service: ProjectServiceDep
) -> Project:
  return await service.get_project(project_id, client_id, user_id)


# Alias Variables

ProjectServiceDep = Annotated[ProjectService, Depends(get_project_service)]

VerifiedProjectDep = Annotated[Project, Depends(get_verified_project)]