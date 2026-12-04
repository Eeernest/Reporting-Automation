from decimal import Decimal
from typing import Any

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

import app.core.dto as d
from app.models.expense_model import Expense
from app.models.item_model import Item
from app.models.project_model import Project

class AnalyticsRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  async def get_project_profit(
    self,
    project_id: int,
  ) -> d.ProjectProfit:
    item_value_subq = (
      select(func.coalesce(func.sum(Item.value), Decimal("0.00")))
      .where(
        Item.project_id == project_id,
        Item.value.isnot(None)
      )
      .scalar_subquery()
    )

    expense_amount_subq = (
      select(func.coalesce(func.sum(Expense.amount), Decimal("0.00")))
      .where(
        Expense.project_id == project_id,
        Expense.amount.isnot(None)
      )
      .scalar_subquery()
    )

    stmt = select(
      item_value_subq,
      expense_amount_subq,
    )

    result = await self.session.execute(stmt)

    total_item_value, total_expense_amount = result.one()

    profit = total_item_value - total_expense_amount

    return d.ProjectProfit(
      total_item_value=total_item_value,
      total_expense_amount=total_expense_amount,
      profit=profit
    )

  async def get_item_type_avg_profit(self, user_id: int) -> list[d.ItemTypeAvgProfit]:
    expense_cte = (
      select(
        Expense.item_id,
        func.sum(Expense.amount).label("summed_expenses")
      )
      .join(Project, Project.id == Expense.project_id)
      .where(
        Project.user_id == user_id,
        Expense.item_id.isnot(None),
        Expense.amount.isnot(None)
      )
      .group_by(Expense.item_id)
      .cte("item_expense_summary")
    )

    stmt = (
      select(
        Item.item_type,
        func.count(Item.id).label("items_count"),
        func.avg(Item.value - expense_cte.c.summed_expenses).label("average_profit")
      )
      .join(Project, Project.id == Item.project_id)
      .join(expense_cte, expense_cte.c.item_id == Item.id)
      .where(
        Project.user_id == user_id,
        Item.value.isnot(None)
      )
      .group_by(Item.item_type)
    )

    result = await self.session.execute(stmt)

    return list(result.mappings().all())