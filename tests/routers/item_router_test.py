from fastapi import status
import pytest

import app.core.exceptions as e

# Item Model

# register_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_register_item_success(integ_item_router, registered_project_obj):
  client = registered_project_obj.client_id
  project = registered_project_obj.id
  
  request = {
    "name": "test item",
    "item_type": "Wardrobe",
    "item_status": "Measurements",
    "value": "2700.32",
    "description": "test description"
  }

  result = await integ_item_router.post(
    f"/clients/{client}/projects/{project}/items",
    json=request
  )
  
  data = result.json()

  assert result.status_code == status.HTTP_201_CREATED
  assert data["id"]
  assert data["project_id"]
  assert data["name"]


@pytest.mark.anyio
@pytest.mark.integration
async def test_register_item_credentials_validation_error(
  integ_item_router,
  registered_project_obj
):
  client = registered_project_obj.client_id
  project = registered_project_obj.id
  
  request = {
    "name": "a" * 101,
    "item_type": "invalid_item_type",
    "item_status": "invalid_item_status",
    "value": "1231233232.123123",
    "description": "b" * 301
  }

  result = await integ_item_router.post(
    f"/clients/{client}/projects/{project}/items",
    json=request
  )
  
  data = result.json()

  assert result.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
  assert data["errors"][0]["field_name"] == "name"
  assert data["errors"][1]["field_name"] == "item_type"
  assert data["errors"][2]["field_name"] == "item_status"
  assert data["errors"][3]["field_name"] == "value"
  assert data["errors"][4]["field_name"] == "description"


# get_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_success(
  integ_item_router,
  registered_item_obj,
  registered_project_obj
):
  result = await integ_item_router.get(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"] == registered_item_obj.id
  assert data["project_id"] == registered_item_obj.project_id
  assert data["name"] == registered_item_obj.name
  assert data["item_type"] == registered_item_obj.item_type
  assert data["item_status"] == registered_item_obj.item_status
  assert data["description"] == registered_item_obj.description

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_item_not_found_error(integ_item_router):
  result = await integ_item_router.get(f"/projects/{1234}/items/{4321}")

  data = result.json()

  assert result.status_code == status.HTTP_404_NOT_FOUND
  assert data["detail"] == e.ItemNotFoundError.detail


# list_items

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_items_success(integ_item_router, registered_project_obj):
  client = registered_project_obj.client_id
  project = registered_project_obj.id
  
  request = {
  "name": "test item",
  "item_type": "Wardrobe",
  "item_status": "Measurements",
  "description": "test description"
  }

  await integ_item_router.post(
    f"/clients/{client}/projects/{project}/items",
    json=request
  )

  result = await integ_item_router.get(
    f"/clients/{client}/projects/{project}/items"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data[0]["id"]
  assert data[0]["project_id"]
  assert data[0]["name"]
  assert data[0]["item_type"]
  assert data[0]["item_status"]
  assert data[0]["description"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_all_items_return_empty_success(integ_item_router):
  result = await integ_item_router.get(f"/clients/{1231}/projects/{55}/items")

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data == []


# change_item_status

@pytest.mark.anyio
@pytest.mark.integration
async def test_change_item_status_success(integ_item_router, registered_item_obj):
  item = registered_item_obj
  
  request = {"item_status": "Production"}

  result = await integ_item_router.patch(
    f"/projects/{item.project_id}/items/{item.id}/status_history",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["name"]
  assert data["item_status"] == request["item_status"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_change_item_status_alrady_assigned_error(
  integ_item_router,
  registered_item_obj
):
  item = registered_item_obj
  
  request = {"item_status": item.item_status}

  result = await integ_item_router.patch(
    f"/projects/{item.project_id}/items/{item.id}/status_history",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_400_BAD_REQUEST
  assert data["detail"] == e.StatusAlreadyAssignedError.detail


# update_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_update_item_success(
  integ_item_router,
  registered_item_obj,
  registered_project_obj
):
  request = {"name": "updated_name"}

  result = await integ_item_router.patch(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["project_id"]
  assert data["name"] == request["name"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_update_item_invalid_credentials_error(
  integ_item_router,
  registered_item_obj,
  registered_project_obj
):
  request = {
    "name": "a" * 101,
    "item_type": "invalid_item_type",
    "value": "12312312123123.32132",
    "description": "b" * 301
  }

  result = await integ_item_router.patch(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
  assert data["errors"][0]["field_name"] == "name"
  assert data["errors"][1]["field_name"] == "item_type"
  assert data["errors"][2]["field_name"] == "value"
  assert data["errors"][3]["field_name"] == "description"

@pytest.mark.anyio
@pytest.mark.integration
async def test_update_item_no_field_provided_error(
  integ_item_router,
  registered_item_obj,
  registered_project_obj
):
  request = {}

  result = await integ_item_router.patch(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_400_BAD_REQUEST
  assert data["detail"] == e.NoFieldProvidedError.detail


# delete_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_delete_item_success(
  integ_item_router,
  registered_item_obj,
  registered_project_obj
):
  result = await integ_item_router.delete(
    f"/projects/{registered_project_obj.id}/items/{registered_item_obj.id}"
  )

  assert result.status_code == status.HTTP_204_NO_CONTENT


# ItemStatusHistory Model

# get_status_history

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_status_history_success(
  integ_item_router,
  commited_item_status_obj,
  registered_item_obj
):
  item = registered_item_obj
  history = commited_item_status_obj
  
  result = await integ_item_router.get(
    f"/projects/{item.project_id}/items/{history.item_id}/status_history/{history.id}"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["item_id"]
  assert data["item_status"]
  assert data["execution_date"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_status_history_item_status_history_not_found_error(
  integ_item_router,
  registered_item_obj
):
  item = registered_item_obj
  
  result = await integ_item_router.get(
    f"/projects/{item.project_id}/items/{item.id}/status_history/{34}"
  )

  data = result.json()

  assert result.status_code == status.HTTP_404_NOT_FOUND
  assert data["detail"] == e.ItemStatusHistoryNotFoundError.detail


# get_all_status_histories

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_all_status_histories_success(
  integ_item_router,
  registered_item_obj,
  commited_item_status_obj
):
  item = registered_item_obj
  history = commited_item_status_obj
  
  result = await integ_item_router.get(
    f"/projects/{item.project_id}/items/{history.item_id}/status_history"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data[0]["id"]
  assert data[0]["item_id"]
  assert data[0]["item_status"]
  assert data[0]["execution_date"]


# update_status_history

@pytest.mark.anyio
@pytest.mark.integration
async def test_update_sattus_history_success(
  integ_item_router,
  registered_item_obj,
  commited_item_status_obj
):
  item = registered_item_obj
  history = commited_item_status_obj

  request = {"item_status": "Production"}

  result = await integ_item_router.patch(
    f"/projects/{item.project_id}/items/{history.item_id}/status_history/{history.id}",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["id"]
  assert data["item_id"]
  assert data["item_status"] == request["item_status"]

@pytest.mark.anyio
@pytest.mark.integration
async def test_update_sattus_history_no_field_provided_error(
  integ_item_router,
  registered_item_obj,
  commited_item_status_obj
):
  item = registered_item_obj
  history = commited_item_status_obj

  request = {}

  result = await integ_item_router.patch(
    f"/projects/{item.project_id}/items/{history.item_id}/status_history/{history.id}",
    json=request
  )

  data = result.json()

  assert result.status_code == status.HTTP_400_BAD_REQUEST
  assert data["detail"] == e.NoFieldProvidedError.detail


# delete_status_history

@pytest.mark.anyio
@pytest.mark.integration
async def test_delete_status_history_success(
  integ_item_router,
  registered_item_obj,
  commited_item_status_obj
):
  item = registered_item_obj
  history = commited_item_status_obj

  result = await integ_item_router.delete(
    f"/projects/{item.project_id}/items/{history.item_id}/status_history/{history.id}"
  )

  assert result.status_code == status.HTTP_204_NO_CONTENT