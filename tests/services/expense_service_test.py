from tkinter import N

import pytest
from sqlalchemy.exc import IntegrityError

import app.core.exceptions as e

# register_expense

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_expense_success(
  mock_expense_repo,
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj,
):
  mock_expense_repo.create_expense.return_value = unit_expense_obj
  mock_expense_session.commit.return_value = None

  result = await unit_expense_service.register_expense(
    project_id=unit_expense_obj.id,
    item_id=unit_expense_obj.id,
    expense_type=unit_expense_obj.expense_type,
    amount=unit_expense_obj.amount
  )

  assert result == unit_expense_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_expense_database_error(
  mock_expense_repo,
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj,
):
  mock_expense_repo.create_expense.side_effect = IntegrityError(
    "stmt",
    "params",
    "unknown_error"
  )

  mock_expense_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_expense_service.register_expense(
      project_id=unit_expense_obj.id,
      item_id=unit_expense_obj.id,
      expense_type=unit_expense_obj.expense_type,
      amount=unit_expense_obj.amount
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# get_expense

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_expense_success(
  mock_expense_repo,
  unit_expense_service,
  unit_expense_obj,
  unit_client_obj
):
  mock_expense_repo.get_by_id_for_user.return_value = unit_expense_obj

  result = await unit_expense_service.get_expense(
    expense_id=unit_expense_obj.id,
    project_id=unit_expense_obj.project_id,
    user_id=unit_client_obj.user_id,
    item_id=unit_expense_obj.item_id
  )

  assert result == unit_expense_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_expense_no_item_id_success(
  mock_expense_repo,
  unit_expense_service,
  unit_expense_obj,
  unit_client_obj
):
  unit_expense_obj.item_id = None
  
  mock_expense_repo.get_by_id_for_user.return_value = unit_expense_obj

  result = await unit_expense_service.get_expense(
    expense_id=unit_expense_obj.id,
    project_id=unit_expense_obj.project_id,
    user_id=unit_client_obj.user_id
  )

  assert result == unit_expense_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_expense_not_found_error(mock_expense_repo, unit_expense_service):
  mock_expense_repo.get_by_id_for_user.return_value = None

  with pytest.raises(e.ExpenseNotFoundError) as exc:
    await unit_expense_service.get_expense(1231, 213, 12)

  assert isinstance(exc.value, e.ExpenseNotFoundError)
  assert exc.value.detail == e.ExpenseNotFoundError.detail


# list_expenses

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_expenses_success(
  mock_expense_repo,
  unit_expense_service,
  unit_expense_obj
):
  mock_expense_repo.list_expenses_for_user.return_value = [unit_expense_obj]

  result = await unit_expense_service.list_expenses(
    unit_expense_obj.project_id,
    unit_expense_obj.item_id
  )

  assert len(result) == 1
  assert result[0] == unit_expense_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_expenses_no_item_id_success(
  mock_expense_repo,
  unit_expense_service,
  unit_expense_obj
):
  unit_expense_obj.item_id = None

  mock_expense_repo.list_expenses_for_user.return_value = [unit_expense_obj]

  result = await unit_expense_service.list_expenses(unit_expense_obj.project_id)

  assert len(result) == 1
  assert result[0] == unit_expense_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_expenses_return_empty_list_success(
  mock_expense_repo,
  unit_expense_service
):
  mock_expense_repo.list_expenses_for_user.return_value = []

  result = await unit_expense_service.list_expenses(4320)

  assert len(result) == 0
  assert result == []


# update_expense

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_expense_success(
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj
):
  mock_expense_session.commit.return_value = None

  result = await unit_expense_service.update_expense(
    unit_expense_obj,
    {"amount": 1231.23}
  )

  assert result.amount == 1231.23

@pytest.mark.anyio
@pytest.mark.unit
async def test_udpate_expense_no_field_provided_error(
  unit_expense_service,
  unit_expense_obj
):
  with pytest.raises(e.NoFieldProvidedError) as exc:
    await unit_expense_service.update_expense(unit_expense_obj, {})

  assert isinstance(exc.value, e.NoFieldProvidedError)
  assert exc.value.detail == e.NoFieldProvidedError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_udpate_expense_database_integrity_error(
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj
):
  mock_expense_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_expense_service.update_expense(unit_expense_obj, {"amount": 321})

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# delete_expense

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_expense_success(
  mock_expense_repo,
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj
):
  mock_expense_repo.delete_expense.return_value = None
  mock_expense_session.commit.return_value = None

  result = await unit_expense_service.delete_expense(unit_expense_obj)

  assert result is None

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_expense_database_integrity_error(
  mock_expense_repo,
  mock_expense_session,
  unit_expense_service,
  unit_expense_obj
):
  mock_expense_repo.delete_expense.return_value = N
  mock_expense_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_expense_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_expense_service.delete_expense(unit_expense_obj)

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail