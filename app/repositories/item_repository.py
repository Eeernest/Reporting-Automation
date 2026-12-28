from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.client_model import Client
from app.models.item_model import Item
from app.models.item_status_history_model import ItemStatusHistory
from app.models.project_model import Project

class ItemRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  # Main Methods

  # Item Model

  async def create_item(self, item_obj: Item) -> Item:
    self.session.add(item_obj)
    await self.session.flush()

    return item_obj

  async def get_by_id_for_user(
    self,
    item_id: int,
    project_id: int,
    user_id: int
  ) -> Item | None:
    stmt = (
      select(Item)
      .join(Project, Project.id == Item.project_id)
      .join(Client, Client.id == Project.client_id)
      .where(
        Item.id == item_id,
        Project.id == project_id,
        Client.user_id == user_id
      )
    )

    result = await self.session.execute(stmt)

    return result.scalar_one_or_none()

  async def list_items_for_user(self, project_id: int) -> list[Item]:
    stmt = (
      select(Item)
      .where(Item.project_id == project_id)
    )

    result = await self.session.execute(stmt)

    return list(result.scalars().all())

  async def delete_item(self, item_obj: Item) -> None:
    await self.session.delete(item_obj)


  # ItemStatusHistory Model

  async def create_status_history(
    self,
    item_status_obj: ItemStatusHistory
  ) -> ItemStatusHistory:
    self.session.add(item_status_obj)
    await self.session.flush()

    return item_status_obj


  async def get_by_id_for_item(
    self,
    status_id: int,
    item_id: int,
    user_id: int
  ) -> ItemStatusHistory | None:
    stmt = (
      select(ItemStatusHistory)
      .join(Item, Item.id == ItemStatusHistory.item_id)
      .join(Project, Project.id == Item.project_id)
      .join(Client, Client.id == Project.client_id)
      .where(
        ItemStatusHistory.id == status_id,
        Item.id == item_id,
        Client.user_id == user_id
      )
    )

    result = await self.session.execute(stmt)

    return result.scalar_one_or_none()

  async def get_all_status_histories_by_owner(
    self,
    item_id: int
  ) -> list[ItemStatusHistory]:
    stmt = (
      select(ItemStatusHistory)
      .where(
        ItemStatusHistory.item_id == item_id
      )
    )

    result = await self.session.execute(stmt)

    return list(result.scalars().all())

  async def delete_status_history(self, status_history: ItemStatusHistory) -> None:
    await self.session.delete(status_history)