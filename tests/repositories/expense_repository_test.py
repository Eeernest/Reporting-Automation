import pytest

# create_expense

@pytest.mark.anyio
@pytest.mark.integration
async def test_create_expense_success(integ_expense_repo, integ_expense_obj):
  result = await integ_expense_repo.create_expense(integ_expense_obj)

  assert result == integ_expense_obj
  assert result.id

@pytest.mark.anyio
@pytest.mark.integration
async def test_create_expense_only_required_success(integ_expense_repo, integ_expense_obj):
  integ_expense_obj.item_id = None
  integ_expense_obj.amount = None

  result = await integ_expense_repo.create_expense(integ_expense_obj)

  assert result == integ_expense_obj
  assert result.id


# get_by_id_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_success(
  integ_expense_repo,
  registered_expense_obj,
  registered_client_obj
):
  result = await integ_expense_repo.get_by_id_for_user(
    expense_id=registered_expense_obj.id,
    project_id=registered_expense_obj.project_id,
    user_id=registered_client_obj.user_id,
    item_id=registered_expense_obj.item_id
  )

  assert result == registered_expense_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_no_item_id_success(
  integ_expense_repo,
  registered_expense_obj,
  registered_client_obj
):
  registered_expense_obj.item_id = None

  result = await integ_expense_repo.get_by_id_for_user(
    expense_id=registered_expense_obj.id,
    project_id=registered_expense_obj.project_id,
    user_id=registered_client_obj.user_id
  )

  assert result == registered_expense_obj
  assert result.item_id is None

@pytest.mark.anyio
@pytest.mark.integration
async def test_get_by_id_for_user_return_none(integ_expense_repo):
  result = await integ_expense_repo.get_by_id_for_user(1231, 4324, 1231)

  assert result is None


# list_expenses_for_user

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_for_user_success(
  integ_expense_repo,
  registered_expense_obj
):
  result = await integ_expense_repo.list_expenses_for_user(
    registered_expense_obj.project_id,
    registered_expense_obj.item_id
  )

  assert len(result) == 1
  assert result[0] == registered_expense_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_for_user_no_item_id_success(
  integ_expense_repo,
  registered_expense_obj
):
  registered_expense_obj.item_id = None
  
  result = await integ_expense_repo.list_expenses_for_user(
    registered_expense_obj.project_id
  )

  assert len(result) == 1
  assert result[0] == registered_expense_obj

@pytest.mark.anyio
@pytest.mark.integration
async def test_list_expenses_for_user_return_empty_list_success(integ_expense_repo):
  result = await integ_expense_repo.list_expenses_for_user(321, 32)

  assert len(result) == 0
  assert result == []


# delete_expense

@pytest.mark.anyio
@pytest.mark.integration
async def tset_delete_expense_success(integ_expense_repo, registered_expense_obj):
  await integ_expense_repo.delete_expense(registered_expense_obj)

  still_exists = await integ_expense_repo.get_by_id_and_owner(
    expense_id=registered_expense_obj.id,
    project_id=registered_expense_obj.project_id,
    item_id=registered_expense_obj.item_id
  )

  assert still_exists is None