from decimal import Decimal

import pytest

# calculate_project_profit

@pytest.mark.anyio
@pytest.mark.unit
async def test_calculate_project_profit_success(
  mock_analytics_repo,
  unit_analytics_service,
  unit_project_obj
):
  profit = Decimal("1232.32")
  
  mock_analytics_repo.calculate_project_profit.return_value = profit

  result = await unit_analytics_service.calculate_project_profit(unit_project_obj.id)

  assert result["profit"] == profit