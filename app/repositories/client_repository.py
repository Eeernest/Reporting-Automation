from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.client_model import Client

class ClientRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  # Main Methods

  async def create_client(self, client_obj: Client) -> Client:
    self.session.add(client_obj)
    await self.session.flush()

    return client_obj

  async def delete_client(self, client_obj: Client) -> None:
    await self.session.delete(client_obj)

  async def get_by_id_and_owner(self, client_id: int, user_id: int) -> Client | None:
    stmt = (
      select(Client)
      .where(
        Client.id == client_id,
        Client.user_id == user_id
      )
    )

    result = await self.session.execute(stmt)

    return result.scalar_one_or_none()

  async def get_all_by_owner(self, user_id: int) -> list[Client]:
    stmt = (
      select(Client)
      .where(
        Client.user_id == user_id
      )
    )

    result = await self.session.execute(stmt)

    return list(result.scalars().all())