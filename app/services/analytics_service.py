from decimal import Decimal

import app.core.dto as d
from app.repositories.analytics_repository import AnalyticsRepository

class AnalyticsService:
  def __init__(self, analytics_repo: AnalyticsRepository):
    self.analytics_repo = analytics_repo

  # Main Methods

  async def calculate_project_profit(self, project_id: int) -> dict[str, Decimal]:
    profit = await self.analytics_repo.calculate_project_profit(project_id)

    return {"profit": profit}

  async def get_item_status_avg_profit(self, user_id: int) -> list[d.ItemTypeAvgProfit]:
    return await self.analytics_repo.get_item_type_avg_profit(user_id)