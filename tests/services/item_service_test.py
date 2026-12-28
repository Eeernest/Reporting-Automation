from tkinter import N

import pytest
from sqlalchemy.exc import IntegrityError

import app.core.exceptions as e

# Item Model

# register_item

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_item_success(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj,
  unit_item_status_obj
):
  mock_item_repo.create_item.return_value = unit_item_obj
  mock_item_repo.create_status_history.return_value = unit_item_status_obj

  mock_item_session.commit.return_value = None

  result = await unit_item_service.register_item(
    project_id=unit_item_obj.project_id,
    name=unit_item_obj.name,
    item_type=unit_item_obj.item_type,
    item_status=unit_item_obj.item_status,
    description=unit_item_obj.description,
    value=unit_item_obj.value,
    execution_date=unit_item_status_obj.execution_date
  )

  assert result == unit_item_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_item_add_item_database_error(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj,
  unit_item_status_obj
):
  mock_item_repo.create_item.side_effect = IntegrityError(
    "stmt",
    "params",
    "unknown_error"
  )

  mock_item_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.register_item(
      project_id=unit_item_obj.project_id,
      name=unit_item_obj.name,
      item_type=unit_item_obj.item_type,
      item_status=unit_item_obj.item_status,
      description=unit_item_obj.description,
      value=unit_item_obj.value,
      execution_date=unit_item_status_obj.execution_date
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_item_add_status_history_database_error(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj,
  unit_item_status_obj
):
  mock_item_repo.create_item.return_value = unit_item_obj
  mock_item_repo.create_status_history.side_effect = IntegrityError(
    "stmt",
    "params",
    "unknown_error"
  )

  mock_item_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.register_item(
      project_id=unit_item_obj.project_id,
      name=unit_item_obj.name,
      item_type=unit_item_obj.item_type,
      item_status=unit_item_obj.item_status,
      value=unit_item_obj.value,
      description=unit_item_obj.description,
      execution_date=unit_item_status_obj.execution_date
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# get_item

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_item_success(
  mock_item_repo,
  unit_item_service,
  unit_item_obj,
  unit_client_obj
):
  mock_item_repo.get_by_id_for_user.return_value = unit_item_obj

  result = await unit_item_service.get_item(
    unit_item_obj.id,
    unit_item_obj.project_id,
    unit_client_obj.user_id
  )

  assert result == unit_item_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_client_not_found_error(mock_item_repo, unit_item_service):
  mock_item_repo.get_by_id_for_user.return_value = None

  with pytest.raises(e.ItemNotFoundError) as exc:
    await unit_item_service.get_item(13213, 34 ,32)

  assert isinstance(exc.value, e.ItemNotFoundError)
  assert exc.value.detail == e.ItemNotFoundError.detail


# list_items

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_items_success(mock_item_repo, unit_item_service, unit_item_obj):
  mock_item_repo.list_items_for_user.return_value = [unit_item_obj]

  result = await unit_item_service.list_items(unit_item_obj.project_id)

  assert len(result) == 1
  assert result[0] == unit_item_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_list_items_return_empty_list_success(mock_item_repo, unit_item_service):
  mock_item_repo.list_items_for_user.return_value = []

  result = await unit_item_service.list_items(133123)

  assert len(result) == 0
  assert result == []


# change_item_status

@pytest.mark.anyio
@pytest.mark.unit
async def test_change_item_status_success(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj,
  unit_item_status_obj
):
  unit_item_status_obj.item_status = "Kitchen"
  
  mock_item_repo.create_status_history.return_value = unit_item_status_obj
  mock_item_session.commit.return_value = None

  result = await unit_item_service.change_item_status(
    item_obj=unit_item_obj,
    item_status="Kitchen"
  )

  assert result.item_status == "Kitchen"
  assert result.item_status == unit_item_status_obj.item_status

@pytest.mark.anyio
@pytest.mark.unit
async def test_change_item_status_already_assigner_error(
  unit_item_service,
  unit_item_obj
):
  with pytest.raises(e.StatusAlreadyAssignedError) as exc:
    await unit_item_service.change_item_status(
      item_obj=unit_item_obj,
      item_status=unit_item_obj.item_status
    )

  assert isinstance(exc.value, e.StatusAlreadyAssignedError)
  assert exc.value.detail == e.StatusAlreadyAssignedError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_change_item_status_add_status_history_failure(
  mock_item_repo,
  unit_item_service,
  unit_item_obj
):
  mock_item_repo.create_status_history.side_effect = IntegrityError(
    "stmt",
    "paramse",
    "db_error"
  )

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.change_item_status(
      item_obj=unit_item_obj,
      item_status="Kitchen"
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_change_item_status_commit_failure(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj,
  unit_item_status_obj
):
  unit_item_status_obj.item_status = "Kitchen"
  
  mock_item_repo.create_status_history.return_value = unit_item_status_obj
  mock_item_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.change_item_status(
      item_obj=unit_item_obj,
      item_status="Kitchen"
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# update_item

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_item_success(mock_item_session, unit_item_service, unit_item_obj):
  mock_item_session.commit.return_value = None

  result = await unit_item_service.update_item(unit_item_obj, {"name": "updated_name"})

  assert result.name == "updated_name"

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_item_no_field_provided_error(unit_item_service, unit_item_obj):
  with pytest.raises(e.NoFieldProvidedError) as exc:
    await unit_item_service.update_item(unit_item_obj, {})

  assert isinstance(exc.value, e.NoFieldProvidedError)
  assert exc.value.detail == e.NoFieldProvidedError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_item_database_integrity_error(
  mock_item_session,
  unit_item_service,
  unit_item_obj
):
  mock_item_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_item_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.update_item(unit_item_obj, {"name": "new name"})

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# delete_item

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_item_success(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj
):
  mock_item_repo.delete_item.return_value = None
  mock_item_session.commit.return_value = None

  result = await unit_item_service.delete_item(unit_item_obj)

  assert result is None

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_item_database_integrity_error(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_obj
):
  mock_item_repo.delete_item.return_value = None
  mock_item_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_item_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.delete_item(unit_item_obj)

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# ItemStatusHistory Model

# get_status_history

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_satatus_history_success(
  mock_item_repo,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_repo.get_status_history_by_id_and_owner.return_value = unit_item_status_obj

  result = await unit_item_service.get_status_history(
    unit_item_status_obj.id,
    unit_item_status_obj.item_id
  )

  assert result == unit_item_status_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_status_history_item_status_history_not_found_error(
  mock_item_repo,
  unit_item_service
):
  mock_item_repo.get_status_history_by_id_and_owner.return_value = None

  with pytest.raises(e.ItemStatusHistoryNotFoundError) as exc:
    await unit_item_service.get_status_history(21, 34)

  assert isinstance(exc.value, e.ItemStatusHistoryNotFoundError)
  assert exc.value.detail == e.ItemStatusHistoryNotFoundError.detail


# get_all_status_histories

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_all_status_histories_success(
  mock_item_repo,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_repo.get_all_status_histories_by_owner.return_value = [unit_item_status_obj]

  result = await unit_item_service.get_all_status_histories(unit_item_status_obj.item_id)

  assert len(result) == 1
  assert result[0] == unit_item_status_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_all_status_histories_return_empty_list_success(
  mock_item_repo,
  unit_item_service
):
  mock_item_repo.get_all_status_histories_by_owner.return_value = []

  result = await unit_item_service.get_all_status_histories(99)

  assert len(result) == 0
  assert result == []


# update_status_history

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_status_history_success(
  mock_item_session,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_session.commit.return_value = None

  result = await unit_item_service.update_status_history(
    unit_item_status_obj,
    {"item_status": "Production"}
  )

  assert result.item_status == "Production"

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_status_history_no_field_provided_error(
  unit_item_service,
  unit_item_status_obj
):
  with pytest.raises(e.NoFieldProvidedError) as exc:
    await unit_item_service.update_status_history(
      unit_item_status_obj,
      {}
    )

  assert isinstance(exc.value, e.NoFieldProvidedError)
  assert exc.value.detail == e.NoFieldProvidedError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_status_history_database_integrity_error(
  mock_item_session,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_item_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.update_status_history(
      unit_item_status_obj,
      {"item_status": "Production"}
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# delete_status_history

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_status_history_success(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_repo.delete_status_history.return_value = None
  mock_item_session.commit.return_value = None

  result = await unit_item_service.delete_status_history(unit_item_status_obj)

  assert result is None


@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_status_history_database_integrity_error(
  mock_item_repo,
  mock_item_session,
  unit_item_service,
  unit_item_status_obj
):
  mock_item_repo.delete_status_history.return_value = None
  mock_item_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_item_session.refresh.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_item_service.delete_status_history(unit_item_status_obj)

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail