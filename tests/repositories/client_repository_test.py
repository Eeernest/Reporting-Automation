import pytest

# create_client

@pytest.mark.anyio
@pytest.mark.integration
async def test_create_client(integ_client_repo, integ_client_obj):
  result = await integ_client_repo.create_client(integ_client_obj)

  assert result.id
  assert result == integ_client_obj


# get_by_id_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_success(integ_client_repo, registered_client_obj):
  result = await integ_client_repo.get_by_id_for_user(
    registered_client_obj.id,
    registered_client_obj.user_id
  )

  assert result == registered_client_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_none_success(integ_client_repo):
  result = await integ_client_repo.get_by_id_for_user(12, 12)

  assert result == None


# list_clients_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_clients_for_user_success(integ_client_repo, registered_client_obj):
  result = await integ_client_repo.list_clients_for_user(registered_client_obj.user_id)

  assert len(result) == 1
  assert result[0] == registered_client_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_all_by_owner_return_none_success(integ_client_repo):
  result = await integ_client_repo.list_clients_for_user(11235813)

  assert len(result) == 0


# delete_client

@pytest.mark.anyio
@pytest.mark.integration
async def test_delete_client(integ_client_repo, registered_client_obj):
  await integ_client_repo.delete_client(registered_client_obj)

  still_exists = await integ_client_repo.get_by_id_for_user(
    registered_client_obj.id,
    registered_client_obj.user_id
  )

  assert still_exists is None