import pytest

# Item Model

# create_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_create_item_success(integ_item_repo, integ_item_obj):
  result = await integ_item_repo.create_item(integ_item_obj)

  assert result.id
  assert result == integ_item_obj


# get_by_id_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_success(
  integ_item_repo,
  registered_item_obj,
  registered_client_obj
):
  result = await integ_item_repo.get_by_id_for_user(
    registered_item_obj.id,
    registered_item_obj.project_id,
    registered_client_obj.user_id
  )

  assert result == registered_item_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_return_none_success(integ_item_repo):
  result = await integ_item_repo.get_by_id_for_user(123, 432, 321)

  assert result == None


# lsit_items_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_items_for_user_success(
  integ_item_repo,
  registered_item_obj,
):
  result = await integ_item_repo.list_items_for_user(
    registered_item_obj.project_id
  )

  assert len(result) == 1
  assert result[0] == registered_item_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_itmes_for_user_return_empty_list_success(integ_item_repo):
  result = await integ_item_repo.list_items_for_user(44)

  assert len(result) == 0
  assert result == []


# delete_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_delete_item_success(
  integ_item_repo,
  registered_item_obj,
  registered_client_obj
):
  await integ_item_repo.delete_item(registered_item_obj)

  still_exists = await integ_item_repo.get_by_id_for_user(
    registered_item_obj.id,
    registered_item_obj.project_id,
    registered_client_obj.user_id
  )

  assert still_exists is None


# ItemStatusModel

# create_status_history

@pytest.mark.anyio
@pytest.mark.integration
async def test_create_status_history(integ_item_repo, integ_item_status_obj):
  result = await integ_item_repo.create_status_history(integ_item_status_obj)

  assert result.id
  assert result == integ_item_status_obj


# get_by_id_for_item

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_item_success(
  integ_item_repo,
  commited_item_status_obj,
  registered_client_obj
):
  result = await integ_item_repo.get_by_id_for_item(
    commited_item_status_obj.id,
    commited_item_status_obj.item_id,
    registered_client_obj.user_id
  )

  assert result == commited_item_status_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_item_return_none_success(
  integ_item_repo
):
  result = await integ_item_repo.get_by_id_for_item(21, 13, 42)

  assert result is None


# get_all_status_histories_by_owner

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_all_status_histories_by_owner_success(
  integ_item_repo,
  commited_item_status_obj
):
  result = await integ_item_repo.get_all_status_histories_by_owner(
    commited_item_status_obj.item_id
  )

  assert len(result) == 1
  assert result[0] == commited_item_status_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_all_status_histories_by_owner_return_empty_list_success(
  integ_item_repo
):
  result = await integ_item_repo.get_all_status_histories_by_owner(45)

  assert len(result) == 0
  assert result == []


# delete_status_history

@pytest.mark.anyio
@pytest.mark.integration
async def test_delete_status_history_success(
  integ_item_repo,
  commited_item_status_obj,
  registered_client_obj
):
  await integ_item_repo.delete_status_history(commited_item_status_obj)

  result = await integ_item_repo.get_by_id_for_item(
    commited_item_status_obj.id,
    commited_item_status_obj.item_id,
    registered_client_obj.user_id
  )

  assert result is None