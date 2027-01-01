from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

import app.core.dto as d
from app.models.client_model import Client
from app.models.expense_model import Expense
from app.models.item_model import Item
from app.models.item_status_history_model import ItemStatusHistory
from app.models.project_model import Project

class AnalyticsRepository:
  def __init__(self, session: AsyncSession):
    self.session = session

  # Main Methods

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

  async def list_project_profits(
    self,
    user_id: int,
    start_date: date | None = None,
    end_date: date | None = None
  ) -> list[d.ProjectProfitSummary]:
    project = (
      select(
        Project.id,
        Project.name
      )
      .join(Client, Client.id == Project.client_id)
      .where(
        Project.act_end_date.isnot(None),
        Client.user_id == user_id
      )
    )

    if start_date:
      project = project.where(Project.act_end_date >= start_date)

    if end_date:
      project = project.where(Project.act_end_date <= end_date)

    project_cte = project.cte("verified_project")

    item_cte = (
      select(
        Item.project_id,
        func.sum(Item.value).label("summed_item_value")
      )
      .join(project_cte, project_cte.c.id == Item.project_id)
      .where(Item.value.isnot(None))
      .group_by(Item.project_id)
      .cte("total_item_value")
    )

    expense_cte = (
      select(
        Expense.project_id,
        func.sum(Expense.amount).label("summed_expense_amount")
      )
      .join(project_cte, project_cte.c.id == Expense.project_id)
      .where(Expense.amount.isnot(None))
      .group_by(Expense.project_id)
      .cte("total_expense_amount")
    )

    summed_items = func.coalesce(item_cte.c.summed_item_value, Decimal("0.00"))
    summed_expenses = func.coalesce(expense_cte.c.summed_expense_amount, Decimal("0.00"))

    stmt = (
      select(
        project_cte.c.id,
        project_cte.c.name,
        summed_items.label("total_item_value"),
        summed_expenses.label("total_expense_amount"),
        (summed_items - summed_expenses).label("profit")
      )
      .outerjoin(item_cte, item_cte.c.project_id == project_cte.c.id)
      .outerjoin(expense_cte, expense_cte.c.project_id == project_cte.c.id)
    )

    result = await self.session.execute(stmt)

    return list(result.mappings().all())

  # async def get_item_type_avg_profit(self, user_id: int) -> list[d.ItemTypeAvgProfit]:
  #   expense_cte = (
  #     select(
  #       Expense.item_id,
  #       func.sum(Expense.amount).label("summed_expenses")
  #     )
  #     .join(Project, Project.id == Expense.project_id)
  #     .where(
  #       Project.user_id == user_id,
  #       Expense.item_id.isnot(None),
  #       Expense.amount.isnot(None)
  #     )
  #     .group_by(Expense.item_id)
  #     .cte("expense_summary")
  #   )

  #   stmt = (
  #     select(
  #       Item.item_type,
  #       func.count(Item.id).label("items_count"),
  #       func.avg(Item.value - expense_cte.c.summed_expenses).label("average_profit")
  #     )
  #     .join(expense_cte, expense_cte.c.item_id == Item.id)
  #     .where(Item.value.isnot(None))
  #     .group_by(Item.item_type)
  #   )

  #   result = await self.session.execute(stmt)

  #   return list(result.mappings().all())

  # async def get_item_type_avg_status_duration(
  #   self,
  #   user_id: int,
  # ) -> list[d.ItemTypeAvgStatusDuration]:
  #   next_date = func.lead(ItemStatusHistory.execution_date).over(
  #     partition_by=ItemStatusHistory.item_id,
  #     order_by=(ItemStatusHistory.execution_date, ItemStatusHistory.id)
  #   )

  #   status_duration_expr = next_date - ItemStatusHistory.execution_date

  #   duration_cte = (
  #     select(
  #       Item.item_type,
  #       ItemStatusHistory.item_status,
  #       status_duration_expr.label("status_duration")
  #     )
  #     .join(Item, Item.id == ItemStatusHistory.item_id)
  #     .join(Project, Project.id == Item.project_id)
  #     .where(Project.user_id == user_id)
  #     .cte("item_status_duration")
  #   )

  #   stmt = (
  #     select(
  #       duration_cte.c.item_type,
  #       duration_cte.c.item_status,
  #       func.avg(duration_cte.c.status_duration).label("average_status_duration")
  #     )
  #     .where(duration_cte.c.status_duration.isnot(None))
  #     .group_by(
  #       duration_cte.c.item_type,
  #       duration_cte.c.item_status
  #     )
  #   )

  #   result = await self.session.execute(stmt)

  #   return list(result.mappings().all())

  # async def get_prev_month_avg_item_type_status_duration(
  #   self,
  #   user_id: int
  # ) -> list[d.ItemTypeAvgStatusDuration]:
  #   dates = self._prev_month_dates()

  #   next_date = func.lead(ItemStatusHistory.execution_date).over(
  #     partition_by=ItemStatusHistory.item_id,
  #     order_by=(ItemStatusHistory.execution_date, ItemStatusHistory.id)
  #   )

  #   status_duration = next_date - ItemStatusHistory.execution_date

  #   duration_cte = (
  #     select(
  #       Item.item_type,
  #       ItemStatusHistory.item_status,
  #       status_duration.label("status_duration")
  #     )
  #     .join(Item, Item.id == ItemStatusHistory.item_id)
  #     .join(Project, Project.id == Item.project_id)
  #     .where(
  #       Project.user_id == user_id,
  #       Project.act_end_date.isnot(None),
  #       Project.act_end_date >= dates["first_of_prev_month"],
  #       Project.act_end_date <= dates["last_of_prev_month"]
  #     )
  #     .cte("item_status_duration")
  #   )

  #   stmt = (
  #     select(
  #       duration_cte.c.item_type,
  #       duration_cte.c.item_status,
  #       func.avg(duration_cte.c.status_duration).label("average_status_duration")
  #     )
  #     .where(duration_cte.c.status_duration.isnot(None))
  #     .group_by(
  #       duration_cte.c.item_type,
  #       duration_cte.c.item_status,
  #       duration_cte.c.status_duration.isnot(None)
  #     )
  #   )

  #   result = await self.session.execute(stmt)

  #   return list(result.mappings().all())


  # # Helper Methods

  # # Util

  # def _prev_month_dates(self) -> dict[str, date]:
  #   today = date.today()
  #   first_of_current_month = today.replace(day=1)
  #   last_of_prev_month = first_of_current_month - timedelta(days=1)
  #   first_of_prev_month = last_of_prev_month.replace(day=1)

  #   return {
  #     "last_of_prev_month": last_of_prev_month,
  #     "first_of_prev_month": first_of_prev_month
  #   }