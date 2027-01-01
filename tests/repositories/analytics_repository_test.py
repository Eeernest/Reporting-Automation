from datetime import date, timedelta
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


# list_project_profits

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_project_profits_with_dates_success(
  integ_analytics_repo,
  registered_client_obj,
  registered_prev_month_project_obj,
  registered_prev_month_item_obj,
  registered_prev_month_expense_obj
):
  today = date.today()
  first_of_current_month = today.replace(day=1)
  last_of_prev_month = first_of_current_month - timedelta(days=1)
  first_of_prev_month = last_of_prev_month.replace(day=1)

  
  result = await integ_analytics_repo.list_project_profits(
    user_id=registered_client_obj.user_id,
    start_date=first_of_prev_month,
    end_date=last_of_prev_month
  )

  profit = registered_prev_month_item_obj.value - registered_prev_month_expense_obj.amount

  assert len(result) == 2
  assert result[0]["id"] == registered_prev_month_project_obj.id
  assert result[0]["name"] == registered_prev_month_project_obj.name
  assert result[0]["total_item_value"] == registered_prev_month_item_obj.value
  assert result[0]["total_expense_amount"] == registered_prev_month_expense_obj.amount
  assert result[0]["profit"] == profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_project_profits_no_dates_success(
  integ_analytics_repo,
  registered_client_obj,
  registered_project_obj,
  registered_item_obj,
  registered_expense_obj
):
  result = await integ_analytics_repo.list_project_profits(
    user_id=registered_client_obj.user_id
  )

  profit = registered_item_obj.value - registered_expense_obj.amount

  assert len(result) == 1
  assert result[0]["id"] == registered_project_obj.id
  assert result[0]["name"] == registered_project_obj.name
  assert result[0]["total_item_value"] == registered_item_obj.value
  assert result[0]["total_expense_amount"] == registered_expense_obj.amount
  assert result[0]["profit"] == profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_project_profits_return_zero_success(
  integ_analytics_repo,
  registered_client_obj,
  registered_item_obj,
  registered_expense_obj
):
  registered_item_obj.value = None
  registered_expense_obj.amount = None

  result = await integ_analytics_repo.list_project_profits(
    registered_client_obj.user_id
  )

  assert result[0]["profit"] == 0

@pytest.mark.anyio
@pytest.mark.integration
async def test_lsit_project_profits_return_negative_number_success(
  integ_analytics_repo,
  registered_client_obj,
  registered_expense_obj
):
  registered_expense_obj.amount = Decimal("10000.00")

  result = await integ_analytics_repo.list_project_profits(
    registered_client_obj.user_id
  )

  assert result[0]["profit"] < 0

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_project_profits_return_empty_list_success(
  integ_analytics_repo,
  registered_client_obj
):
  result = await integ_analytics_repo.list_project_profits(
    registered_client_obj.user_id
  )

  assert len(result) == 0
  assert result == []


# # get_item_type_avg_profit

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_profit_success(
#   integ_analytics_repo,
#   saved_user_obj,
#   registered_item_obj,
#   registered_expense_obj
# ):
#   result = await integ_analytics_repo.get_item_type_avg_profit(saved_user_obj.id)

#   profit = (registered_item_obj.value - registered_expense_obj.amount)

#   assert len(result) == 1
#   assert result[0]["item_type"] == registered_item_obj.item_type
#   assert result[0]["average_profit"] == profit / result[0]["items_count"]

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_profit_return_empty_list_success(
#   integ_analytics_repo
# ):
#   result = await integ_analytics_repo.get_item_type_avg_profit(4123213)

#   assert result == []


# # get_item_type_avg_status_duration

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_status_duration_success(
#   integ_analytics_repo,
#   saved_user_obj,
#   registered_item_obj,
#   commited_item_status_obj,
#   commited_later_item_status_obj
# ):
#   first_status = commited_item_status_obj
#   second_status = commited_later_item_status_obj
  
#   result = await integ_analytics_repo.get_item_type_avg_status_duration(saved_user_obj.id)

#   duration = second_status.execution_date - first_status.execution_date

#   assert len(result) == 1
#   assert result[0]["item_type"] == registered_item_obj.item_type
#   assert result[0]["average_status_duration"] == Decimal(duration.days) / 1

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_status_duration_return_empty_list_success(
#   integ_analytics_repo
# ):
#   result = await integ_analytics_repo.get_item_type_avg_status_duration(13124)

#   assert len(result) == 0
#   assert result == []


# # get_prev_month_avg_item_type_status_duration

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_avg_item_type_status_duration_success(
#   integ_analytics_repo,
#   registered_prev_month_project_obj,
#   registered_prev_month_item_obj,
#   commited_item_status_obj,
#   commited_later_item_status_obj
# ):
#   commited_item_status_obj.item_id = registered_prev_month_item_obj.id
#   commited_later_item_status_obj.item_id = registered_prev_month_item_obj.id

#   first_status = commited_item_status_obj
#   second_status = commited_later_item_status_obj

#   result = await integ_analytics_repo.get_prev_month_avg_item_type_status_duration(
#     registered_prev_month_project_obj.user_id
#   )

#   duration = second_status.execution_date - first_status.execution_date

#   assert len(result) == 1
#   assert result[0]["item_type"] == registered_prev_month_item_obj.item_type
#   assert result[0]["item_status"] == first_status.item_status
#   assert result[0]["average_status_duration"] == Decimal(duration.days) / 2

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_avg_item_type_status_duration_return_empty_list_success(
#   integ_analytics_repo
# ):
#   result = await integ_analytics_repo.get_prev_month_avg_item_type_status_duration(3123)

#   assert len(result) == 0
#   assert result == []