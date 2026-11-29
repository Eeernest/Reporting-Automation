from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.expense_model import Expense
from app.models.item_model import Item

class AnalyticsRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  async def calculate_project_profit(
    self,
    project_id: int,
  ) -> Decimal:
    item_value_subq = (
      select(func.coalesce(func.sum(Item.value), Decimal("0.00")))
      .where(Item.project_id == project_id)
      .scalar_subquery()
    )

    expense_amount_subq = (
      select(func.coalesce(func.sum(Expense.amount), Decimal("0.00")))
      .where(Expense.project_id == project_id)
      .scalar_subquery()
    )

    stmt = select(
      item_value_subq,
      expense_amount_subq,
    )

    result = await self.session.execute(stmt)

    total_item_value, total_expense_amount = result.one()

    return total_item_value - total_expense_amount