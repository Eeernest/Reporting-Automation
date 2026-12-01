from decimal import Decimal

import pytest

import app.core.dto as d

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


# get_item_type_avg_profit

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_item_type_avg_profit_success(
  mock_analytics_repo,
  unit_analytics_service,
  mock_user_obj,
  unit_item_obj,
  unit_expense_obj
):
  avg_profit = d.ItemTypeAvgProfit(
    item_type=unit_item_obj.item_type,
    items_count=1,
    average_profit=(unit_item_obj.value - unit_expense_obj.amount) / 1
  )

  mock_analytics_repo.get_item_type_avg_profit.return_value = [avg_profit]

  result = await unit_analytics_service.get_item_status_avg_profit(mock_user_obj.id)

  assert len(result) == 1
  assert result[0] == avg_profit

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_item_type_avg_profit_return_empty_list_success(
  mock_analytics_repo,
  unit_analytics_service,
  mock_user_obj
):
  mock_analytics_repo.get_item_type_avg_profit.return_value = []

  result = await unit_analytics_service.get_item_status_avg_profit(mock_user_obj.id)

  assert len(result) == 0
  assert result == []