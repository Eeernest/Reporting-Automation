from datetime import date

import app.core.dto as d
from app.repositories.analytics_repository import AnalyticsRepository

class AnalyticsService:
  def __init__(self, analytics_repo: AnalyticsRepository):
    self.analytics_repo = analytics_repo

  # Main Methods

  async def get_project_profit(self, project_id: int) -> d.ProjectProfit:
    return await self.analytics_repo.get_project_profit(project_id)

  async def list_project_profits(
    self,
    user_id: int,
    start_date: date | None = None,
    end_date: date | None = None
  ) -> list[d.ProjectProfitSummary]:
    return await self.analytics_repo.list_project_profits(
      user_id=user_id,
      start_date=start_date,
      end_date=end_date
    )

  # async def get_item_status_avg_profit(self, user_id: int) -> list[d.ItemTypeAvgProfit]:
  #   return await self.analytics_repo.get_item_type_avg_profit(user_id)

  # async def get_item_type_avg_status_duration(
  #   self,
  #   user_id: int
  # ) -> list[d.ItemTypeAvgStatusDuration]:
  #   return await self.analytics_repo.get_item_type_avg_status_duration(user_id)

  # async def get_prev_month_avg_item_type_status_duration(
  #   self,
  #   user_id: int
  # ) -> list[d.ItemTypeAvgStatusDuration]:
  #   return await self.analytics_repo.get_prev_month_avg_item_type_status_duration(user_id)