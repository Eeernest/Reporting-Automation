from fastapi import status
import pytest

import app.core.exceptions as e

# register_expense

@pytest.mark.anyio
@pytest.mark.integration
async def test_register_expense_success(
  integ_expense_router,
  registered_project_obj,
):
  client_id = registered_project_obj.client_id
  project_id = registered_project_obj.id

  
  request = {
    "expense_type": "Logistics",
    "amount": 2585.23
  }

  result = await integ_expense_router.post(
    f"/clients/{client_id}/projects/{project_id}/expenses",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_201_CREATED
  assert data["id"]
  assert data["project_id"]
  assert data["item_id"] is None
  assert data["expense_type"]
  assert data["amount"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_register_expense_credentials_validation_error(
  integ_expense_router,
  registered_project_obj,
):
  client_id = registered_project_obj.client_id
  project_id = registered_project_obj.id
  
  request = {
    "expense_type": "Invalid Expense",
    "amount": -1234.1231
  }

  result = await integ_expense_router.post(
    f"/clients/{client_id}/projects/{project_id}/expenses",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
  assert data["errors"][0]["field_name"] == "expense_type"
  assert data["errors"][1]["field_name"] == "amount"


# get_expesne

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_expense_success(
  integ_expense_router,
  registered_expense_obj,
):
  project_id = registered_expense_obj.project_id
  expense_id = registered_expense_obj.id
  item_id = registered_expense_obj.item_id

  params = {"item_id": item_id}
  
  result = await integ_expense_router.get(
    f"/projects/{project_id}/expenses/{expense_id}",
    params=params
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["project_id"]
  assert data["item_id"]
  assert data["expense_type"]
  assert data["amount"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_expense_no_item_id_success(
  integ_expense_router,
  registered_expense_obj
):
  registered_expense_obj.item_id = None
  
  project_id = registered_expense_obj.project_id
  expense_id = registered_expense_obj.id

  result = await integ_expense_router.get(
    f"/projects/{project_id}/expenses/{expense_id}"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["project_id"]
  assert data["item_id"] == None
  assert data["expense_type"]
  assert data["amount"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_expense_not_found_error(integ_expense_router):
  result = await integ_expense_router.get(f"/projects/{123}/expenses/{3213}")

  data = result.json()

  assert result.status_code == status.HTTP_404_NOT_FOUND
  assert data["detail"] == e.ExpenseNotFoundError.detail


# list_expenses

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_success(
  integ_expense_router,
  registered_project_obj
):
  client_id = registered_project_obj.client_id
  project_id = registered_project_obj
  
  request = {
    "expense_type": "Logistics",
    "amount": 2585.23
  }

  await integ_expense_router.post(
    f"/clients/{client_id}/projects/{project_id}/expenses",
    json=request
  )
  
  result = await integ_expense_router.get(
    f"/clients/{client_id}/projects/{project_id}/expenses"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert len(data) == 1
  assert data[0]["id"]
  assert data[0]["project_id"]
  assert data[0]["item_id"] is None
  assert data[0]["expense_type"]
  assert data[0]["amount"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_with_item_id_success(
  integ_expense_router,
  registered_project_obj,
  registered_expense_obj
):
  client_id = registered_project_obj.client_id
  project_id = registered_project_obj

  params = {"item_id": registered_expense_obj.item_id}
  
  request = {
    "expense_type": "Logistics",
    "amount": 2585.23
  }

  await integ_expense_router.post(
    f"/clients/{client_id}/projects/{project_id}/expenses",
    json=request
  )
  
  result = await integ_expense_router.get(
    f"/clients/{client_id}/projects/{project_id}/expenses",
    params=params
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert len(data) == 1
  assert data[0]["id"]
  assert data[0]["project_id"]
  assert data[0]["item_id"]
  assert data[0]["expense_type"]
  assert data[0]["amount"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_return_empty_list_success(
  integ_expense_router
):
  result = await integ_expense_router.get(
    f"/clients/{123123}/projects/{12345}/expenses"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert len(data) == 0
  assert data == []


# # update_expense

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_update_expense_for_project(
#   integ_expense_router,
#   registered_expense_obj,
#   registered_project_obj
# ):
#   request = {"amount": 123321.32}

#   result = await integ_expense_router.patch(
#     f"/projects/{registered_project_obj.id}/expenses/{registered_expense_obj.id}",
#     json=request
#   )

#   data = result.json()

#   assert result.status_code == status.HTTP_200_OK
#   assert data["id"]
#   assert data["project_id"]
#   assert data["amount"]

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_udpate_expense_for_project_invalid_credentials_validation_error(
#   integ_expense_router,
#   registered_expense_obj,
#   registered_project_obj
# ):
#   request = {
#     "expense_type": "wrong_expense",
#     "amount": 0.001
#   }

#   result = await integ_expense_router.patch(
#     f"/projects/{registered_project_obj.id}/expenses/{registered_expense_obj.id}",
#     json=request
#   )

#   data = result.json()

#   assert result.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
#   assert data["errors"][0]["field_name"] == "expense_type"
#   assert data["errors"][1]["field_name"] == "amount"

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_update_expense_for_project_no_field_provided_error(
#   integ_expense_router,
#   registered_expense_obj,
#   registered_project_obj
# ):
#   request = {}

#   result = await integ_expense_router.patch(
#     f"/projects/{registered_project_obj.id}/expenses/{registered_expense_obj.id}",
#     json=request
#   )

#   data = result.json()

#   assert result.status_code == status.HTTP_400_BAD_REQUEST
#   assert data["detail"] == e.NoFieldProvidedError.detail



# # delete_expense

# @pytest.mark.anyio
# @pytest.mark.integration
# async def test_delete_expense_for_project_success(
#   integ_expense_router,
#   registered_expense_obj
# ):
#   expense = registered_expense_obj

#   result = await integ_expense_router.delete(
#     f"/projects/{expense.project_id}/expenses/{expense.id}"
#   )

#   assert result.status_code == status.HTTP_204_NO_CONTENT