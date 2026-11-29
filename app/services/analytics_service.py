from decimal import Decimal

from app.repositories.analytics_repository import AnalyticsRepository

class AnalyticsService:
  def __init__(self, analytics_repo: AnalyticsRepository):
    self.analytics_repo = analytics_repo

  # Main Methods

  async def calculate_project_profit(self, project_id: int) -> dict[str, Decimal]:
    profit = await self.analytics_repo.calculate_project_profit(project_id)

    return {"profit": profit}