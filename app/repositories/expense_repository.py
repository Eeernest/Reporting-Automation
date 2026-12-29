from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.client_model import Client
from app.models.expense_model import Expense
from app.models.item_model import Item
from app.models.project_model import Project

class ExpenseRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  # Main Methods

  async def create_expense(self, expense_obj: Expense) -> Expense:
    self.session.add(expense_obj)
    await self.session.flush()

    return expense_obj

  async def delete_expense(self, expense_obj: Expense) -> None:
    await self.session.delete(expense_obj)

  async def get_by_id_for_user(
    self,
    expense_id: int,
    project_id: int,
    user_id: int,
    item_id: int | None = None
  ) -> Expense | None:
    stmt = (
      select(Expense)
      .join(Project, Project.id == Expense.project_id)
      .join(Client, Client.id == Project.client_id)
      .where(
        Expense.id == expense_id,
        Project.id == project_id,
        Client.user_id == user_id
      )
    )

    if item_id:
      stmt = stmt.join(Item, Item.id == Expense.item_id).where(Item.id == item_id)

    result = await self.session.execute(stmt)

    return result.scalar_one_or_none()

  async def get_all_by_owner(
    self,
    project_id: int,
    item_id: int | None = None
  ) -> list[Expense]:
    stmt = (
      select(Expense)
      .where(
        Expense.project_id == project_id
      )
    )

    if item_id:
      stmt.where(Expense.item_id == item_id)

    result = await self.session.execute(stmt)

    return list(result.scalars().all())