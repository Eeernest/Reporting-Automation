from datetime import date

from fastapi import status
import pytest

# calculate_project_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_calculate_project_profit_success(
  integ_analytics_router,
  registered_project_obj,
):
  client = registered_project_obj.client_id
  project = registered_project_obj.id
  
  result = await integ_analytics_router.get(
    f"/clients/{client}/projects/{project}/project-profit"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["total_item_value"]
  assert data["total_expense_amount"]
  assert data["profit"]


# get_prev_month_projects_profit

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_projects_profit_success(
#   integ_analytics_router,
#   registered_prev_month_project_obj
# ):
#   result = await integ_analytics_router.get("/analytics/prev-month-projects-profit")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 1
#   assert data[0]["id"]
#   assert data[0]["name"]
#   assert data[0]["total_item_value"]
#   assert data[0]["total_expense_amount"]
#   assert data[0]["profit"]

# # item and expense obj have project_id from project not from prev month
# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_projects_profit_return_empty_list_success(
#   integ_analytics_router
# ):
#   result = await integ_analytics_router.get("/analytics/prev-month-projects-profit")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 0
#   assert data == []


# # get_item_status_average_profit

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_profit_success(
#   integ_analytics_router,
#   integ_item_router,
#   integ_expense_router,
#   registered_project_obj,
#   registered_item_obj,
# ):
#   item_request = {
#     "name": "test item",
#     "item_type": "Wardrobe",
#     "item_status": "Measurements",
#     "value": "2700.32",
#     "description": "test description"
#   }

#   expense_request = {
#     "expense_type": "Logistics",
#     "amount": 2585.23
#   }

#   await integ_item_router.post(
#     f"/projects/{registered_project_obj.id}/items",
#     json=item_request
#   )

#   await integ_expense_router.post(
#     f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}/expenses",
#     json=expense_request
#   )
  
#   result = await integ_analytics_router.get("/analytics/item-type-avg-profit")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert data[0]["item_type"]
#   assert data[0]["items_count"]
#   assert data[0]["average_profit"]

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_profit_return_empty_list_success(
#   integ_analytics_router
# ):
#   result = await integ_analytics_router.get("/analytics/item-type-avg-profit")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert data == []


# # get_item_type_avg_status_duration

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_status_duration_success(
#   integ_analytics_router,
#   integ_item_router,
#   registered_project_obj,
#   registered_item_obj
# ):
#   change_item_status_request = {
#     "item_status": "Production",
#     "execution_date": date(2026, 10, 15).isoformat()
#   }

#   await integ_item_router.patch(
#     f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}/status_history",
#     json=change_item_status_request
#   )

#   result = await integ_analytics_router.get("/analytics/item-type-avg-status-duration")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 1
#   assert data[0]["item_type"]
#   assert data[0]["item_status"]
#   assert data[0]["average_status_duration"]

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_item_type_avg_status_duration_return_empty_list_success(
#   integ_analytics_router
# ):
#   result = await integ_analytics_router.get("/analytics/item-type-avg-status-duration")

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 0
#   assert data == []


# # get_prev_month_avg_item_type_status_history

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_avg_item_type_duration_success(
#   integ_analytics_router,
#   integ_item_service,
#   registered_prev_month_item_obj
# ): 
#   await integ_item_service.change_item_status(
#     item_obj=registered_prev_month_item_obj,
#     item_status="Production",
#     execution_date=date(2026, 10, 15)
#   )

#   result = await integ_analytics_router.get(
#     "/analytics/prev-month-avg-item-type-status-duration"
#   )

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 1
#   assert data[0]["item_type"]
#   assert data[0]["item_status"]
#   assert data[0]["average_status_duration"]  

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_get_prev_month_avg_item_type_duration_return_empty_list_success(
#   integ_analytics_router
# ):
#   result = await integ_analytics_router.get(
#       "/analytics/prev-month-avg-item-type-status-duration"
#     )

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert len(data) == 0
#   assert data == []