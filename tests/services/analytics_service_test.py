from decimal import Decimal

import pytest

import app.core.dto as d

# get_project_profit

@pytest.mark.anyio
@pytest.mark.unit
async def test_calculate_project_profit_success(
  mock_analytics_repo,
  unit_analytics_service,
  unit_project_obj
):
  project_profit = d.ProjectProfit(
    total_item_value=2400,
    total_expense_amount=1000,
    profit=1400
  )
  
  mock_analytics_repo.get_project_profit.return_value = project_profit

  result = await unit_analytics_service.get_project_profit(unit_project_obj.id)

  assert result["total_item_value"] == project_profit["total_item_value"]
  assert result["total_expense_amount"] == project_profit["total_expense_amount"]
  assert result["profit"] == project_profit["profit"]


# list_project_profits

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_project_profits_success(
  mock_analytics_repo,
  unit_analytics_service,
  unit_project_obj,
  unit_client_obj,
):
  project_profit = d.ProjectProfitSummary(
    id=unit_project_obj.id,
    name=unit_project_obj.name,
    total_item_value=13000,
    total_expense_amount=6000,
    profit=7000
  )

  mock_analytics_repo.list_project_profits.return_value = [project_profit]

  result = await unit_analytics_service.list_project_profits(
    user_id=unit_client_obj.user_id
  )

  assert len(result) == 1
  assert result[0]["id"] == unit_project_obj.id
  assert result[0]["name"] == unit_project_obj.name
  assert result[0]["total_item_value"] == project_profit["total_item_value"]
  assert result[0]["total_expense_amount"] == project_profit["total_expense_amount"]
  assert result[0]["profit"] == project_profit["profit"]

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_project_profits_return_empty_list_success(
  mock_analytics_repo,
  unit_analytics_service
):
  mock_analytics_repo.list_project_profits.return_value = []

  result = await unit_analytics_service.list_project_profits(user_id=8492341)

  assert len(result) == 0
  assert result == []


# get_prev_month_projecrs_profit

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_prev_month_projects_profit_success(
#   mock_analytics_repo,
#   unit_analytics_service,
#   mock_user_obj,
# ):
#   project_profit = d.PrevMonthProjectProfit(
#     id=12313,    
#     name="test project",
#     total_item_value=2400,
#     total_expense_amount=1000,
#     profit=1400
#   )

#   mock_analytics_repo.get_prev_month_projects_profit.return_value = [project_profit]

#   result = await unit_analytics_service.get_prev_month_projects_profit(mock_user_obj.id)

#   assert len(result) == 1
#   assert result[0] == project_profit

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_prev_month_projects_profit_return_empty_list_success(
#   mock_analytics_repo,
#   unit_analytics_service
# ):
#   mock_analytics_repo.get_prev_month_projects_profit.return_value = []

#   result = await unit_analytics_service.get_prev_month_projects_profit(123123)

#   assert len(result) == 0
#   assert result == []


# # get_item_type_avg_profit

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_item_type_avg_profit_success(
#   mock_analytics_repo,
#   unit_analytics_service,
#   mock_user_obj,
#   unit_item_obj,
#   unit_expense_obj
# ):
#   avg_profit = d.ItemTypeAvgProfit(
#     item_type=unit_item_obj.item_type,
#     items_count=1,
#     average_profit=(unit_item_obj.value - unit_expense_obj.amount) / 1
#   )

#   mock_analytics_repo.get_item_type_avg_profit.return_value = [avg_profit]

#   result = await unit_analytics_service.get_item_status_avg_profit(mock_user_obj.id)

#   assert len(result) == 1
#   assert result[0] == avg_profit

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_item_type_avg_profit_return_empty_list_success(
#   mock_analytics_repo,
#   unit_analytics_service,
#   mock_user_obj
# ):
#   mock_analytics_repo.get_item_type_avg_profit.return_value = []

#   result = await unit_analytics_service.get_item_status_avg_profit(mock_user_obj.id)

#   assert len(result) == 0
#   assert result == []


# # get_item_type_avg_status_duration

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_item_type_avg_status_duration_success(
#   mock_analytics_repo,
#   unit_analytics_service,
#   unit_item_obj,
#   mock_user_obj
# ):
#   avg_duration = d.ItemTypeAvgStatusDuration(
#     item_type=unit_item_obj.item_type,
#     item_status=unit_item_obj.item_status,
#     average_status_duration=Decimal("3.00")
#   )

#   mock_analytics_repo.get_item_type_avg_status_duration.return_value = [avg_duration]

#   result = await unit_analytics_service.get_item_type_avg_status_duration(
#     mock_user_obj.id
#   )

#   assert len(result) == 1
#   assert result[0]["item_type"] == avg_duration["item_type"]
#   assert result[0]["item_status"] == avg_duration["item_status"]
#   assert result[0]["average_status_duration"] == avg_duration["average_status_duration"]

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_item_type_avg_status_duration_return_empty_list_success(
#   mock_analytics_repo,
#   unit_analytics_service
# ):
#   mock_analytics_repo.get_item_type_avg_status_duration.return_value = []

#   result = await unit_analytics_service.get_item_type_avg_status_duration(12313)

#   assert len(result) == 0
#   assert result == []


# # get_pref_month_avg_item_type_status_duration

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_prev_month_avg_item_typestatus_duration_success(
#   mock_analytics_repo,
#   unit_analytics_service,
#   unit_item_obj,
#   mock_user_obj
# ):
#   avg_duration = d.ItemTypeAvgStatusDuration(
#     item_type=unit_item_obj.item_type,
#     item_status=unit_item_obj.item_status,
#     average_status_duration=Decimal("3.00")
#   )

#   mock_analytics_repo.get_prev_month_avg_item_type_status_duration.return_value = [
#     avg_duration
#   ]

#   result = await unit_analytics_service.get_prev_month_avg_item_type_status_duration(
#     mock_user_obj.id
#   )

#   assert len(result) == 1
#   assert result[0]["item_type"] == avg_duration["item_type"]
#   assert result[0]["item_status"] == avg_duration["item_status"]
#   assert result[0]["average_status_duration"] == avg_duration["average_status_duration"]

# @pytest.mark.anyio
# @pytest.mark.unit
# async def test_get_prev_month_avg_item_typestatus_duration_return_empty_list_success(
#   mock_analytics_repo,
#   unit_analytics_service
# ):
#   mock_analytics_repo.get_prev_month_avg_item_type_status_duration.return_value = []

#   result = await unit_analytics_service.get_prev_month_avg_item_type_status_duration(4423)

#   assert len(result) == 0
#   assert result == []