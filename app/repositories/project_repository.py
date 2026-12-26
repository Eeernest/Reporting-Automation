from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.client_model import Client
from app.models.project_model import Project

class ProjectRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  # Main Methods

  async def create_project(self, project_obj: Project) -> Project:
    self.session.add(project_obj)
    await self.session.flush()

    return project_obj

  async def delete_project(self, project_obj: Project) -> None:
    await self.session.delete(project_obj)

  # async def get_by_id_for_user(
  #   self,
  #   project_id: int,
  #   client_id: int,
  #   user_id: int
  # ) -> Project | None:
  #   stmt = (
  #     select(Project)
  #     .join(Client, Project.client_id == Client.id)
  #     .where(
  #       Project.id == project_id,
  #       Client.id == client_id,
  #       Client.user_id == user_id
  #     )
  #   )

  #   result = await self.session.execute(stmt)

  #   return result.scalar_one_or_none()

  # async def get_all_by_owner(self, user_id: int, client_id: int) -> list[Project]:
  #   stmt = (
  #     select(Project)
  #     .where(
  #       Project.user_id == user_id,
  #       Project.client_id == client_id
  #     )
  #   )

  #   result = await self.session.execute(stmt)

  #   return list(result.scalars().all())