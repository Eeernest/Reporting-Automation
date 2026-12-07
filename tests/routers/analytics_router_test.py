from fastapi import status
import pytest

# calculate_project_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_calculate_project_profit_success(
  integ_analytics_router,
  registered_project_obj
):
  result = await integ_analytics_router.get(
    f"/projects/{registered_project_obj.id}/analytics/project-profit"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["total_item_value"]
  assert data["total_expense_amount"]
  assert data["profit"]


# get_item_status_average_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_type_avg_profit_success(
  integ_analytics_router,
  integ_item_router,
  integ_expense_router,
  registered_project_obj,
  registered_item_obj,
):
  item_request = {
    "name": "test item",
    "item_type": "Wardrobe",
    "item_status": "Measurements",
    "value": "2700.32",
    "description": "test description"
  }

  expense_request = {
    "expense_type": "Logistics",
    "amount": 2585.23
  }

  await integ_item_router.post(
    f"/projects/{registered_project_obj.id}/items",
    json=item_request
  )

  await integ_expense_router.post(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}/expenses",
    json=expense_request
  )
  
  result = await integ_analytics_router.get("/analytics/item-type-avg-profit")

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data[0]["item_type"]
  assert data[0]["items_count"]
  assert data[0]["average_profit"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_type_avg_profit_return_empty_list_success(
  integ_analytics_router
):
  result = await integ_analytics_router.get("/analytics/item-type-avg-profit")

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data == []