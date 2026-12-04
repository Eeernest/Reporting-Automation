from decimal import Decimal

import pytest

# get_project_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_project_profit_success(
  integ_analytics_repo,
  registered_item_obj,
  registered_expense_obj
):
  result = await integ_analytics_repo.get_project_profit(
    registered_expense_obj.project_id
  )

  profit = registered_item_obj.value - registered_expense_obj.amount

  assert result["total_item_value"] == registered_item_obj.value
  assert result["total_expense_amount"] == registered_expense_obj.amount
  assert result["profit"] == profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_project_profit_return_zero_success(
  integ_analytics_repo,
  registered_item_obj,
  registered_expense_obj
):
  registered_item_obj.value = None
  registered_expense_obj.amount = None

  result = await integ_analytics_repo.get_project_profit(
    registered_item_obj.project_id
  )

  assert result["total_item_value"] == 0
  assert result["total_expense_amount"] == 0
  assert result["profit"] == 0
  

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_project_profit_return_negative_number_success(
  integ_analytics_repo,
  registered_item_obj,
  registered_expense_obj
):
  registered_item_obj.value = Decimal("1100.23")
  registered_expense_obj.amount = Decimal("5000.32")

  result = await integ_analytics_repo.get_project_profit(
    registered_item_obj.project_id
  )

  assert result["profit"] < 0


# get_item_type_avg_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_type_avg_profit_success(
  integ_analytics_repo,
  saved_user_obj,
  registered_item_obj,
  registered_expense_obj
):
  result = await integ_analytics_repo.get_item_type_avg_profit(saved_user_obj.id)

  profit = (registered_item_obj.value - registered_expense_obj.amount)

  assert len(result) == 1
  assert result[0]["item_type"] == registered_item_obj.item_type
  assert result[0]["average_profit"] == profit / result[0]["items_count"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_type_avg_profit_return_empty_list_success(
  integ_analytics_repo
):
  result = await integ_analytics_repo.get_item_type_avg_profit(4123213)

  assert result == []