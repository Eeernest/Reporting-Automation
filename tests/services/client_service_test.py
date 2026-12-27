from tkinter import N

import pytest
from sqlalchemy.exc import IntegrityError

import app.core.exceptions as e

# register_client

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_client_succness(
  mock_client_repo,
  mock_client_session,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.create_client.return_value = unit_client_obj
  mock_client_session.commit.return_value = None

  result = await unit_client_service.register_client(
    user_id=unit_client_obj.user_id,
    name=unit_client_obj.name,
    phone_number=unit_client_obj.phone_number,
    email=unit_client_obj.email,
    notes=unit_client_obj.notes
  )

  assert result == unit_client_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_client_name_error(
  mock_client_repo,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.create_client.side_effect = IntegrityError(
    "stmt",
    "params",
    "user_client_name"
  )

  with pytest.raises(e.NameUnavailableError) as exc:
    await unit_client_service.register_client(
      user_id=unit_client_obj.user_id,
      name=unit_client_obj.name,
      phone_number=unit_client_obj.phone_number,
      email=unit_client_obj.email,
      notes=unit_client_obj.notes
    )

  assert isinstance(exc.value, e.NameUnavailableError)
  assert exc.value.detail == e.NameUnavailableError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_client_email_error(
  mock_client_repo,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.create_client.side_effect = IntegrityError(
    "stmt",
    "params",
    "user_client_email"
  )

  with pytest.raises(e.EmailUnavailableError) as exc:
    await unit_client_service.register_client(
      user_id=unit_client_obj.user_id,
      name=unit_client_obj.name,
      phone_number=unit_client_obj.phone_number,
      email=unit_client_obj.email,
      notes=unit_client_obj.notes
    )

  assert isinstance(exc.value, e.EmailUnavailableError)
  assert exc.value.detail == e.EmailUnavailableError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_client_phone_number_error(
  mock_client_repo,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.create_client.side_effect = IntegrityError(
    "stmt",
    "params",
    "user_client_phone_number"
  )

  with pytest.raises(e.PhoneUnavailableError) as exc:
    await unit_client_service.register_client(
      user_id=unit_client_obj.user_id,
      name=unit_client_obj.name,
      phone_number=unit_client_obj.phone_number,
      email=unit_client_obj.email,
      notes=unit_client_obj.notes
    )

  assert isinstance(exc.value, e.PhoneUnavailableError)
  assert exc.value.detail == e.PhoneUnavailableError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_register_client_database_error(
  mock_client_repo,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.create_client.side_effect = IntegrityError(
    "stmt",
    "params",
    "unknown"
  )

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_client_service.register_client(
      user_id=unit_client_obj.user_id,
      name=unit_client_obj.name,
      phone_number=unit_client_obj.phone_number,
      email=unit_client_obj.email,
      notes=unit_client_obj.notes
    )

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value.detail == e.DatabaseIntegrityError.detail


# update_client

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_client_success(
  mock_client_session,
  unit_client_service,
  unit_client_obj
):
  mock_client_session.commit.return_value = None

  result = await unit_client_service.update_client(
    unit_client_obj,
    {"name": "updated name"}
  )

  assert result.name == "updated name"

@pytest.mark.anyio
@pytest.mark.unit
async def test_update_client_no_field_provided_error(
  unit_client_service,
  unit_client_obj
):
  with pytest.raises(e.NoFieldProvidedError) as exc:
    await unit_client_service.update_client(unit_client_obj, {})

  assert isinstance(exc.value, e.NoFieldProvidedError)
  assert exc.value.detail == e.NoFieldProvidedError.detail

@pytest.mark.anyio
@pytest.mark.unit
async def test_updae_client_duplicate_param_error(
  mock_client_session,
  unit_client_service,
  unit_client_obj
):
  mock_client_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "user_client_name"
  )

  mock_client_session.rollback.return_value = None

  with pytest.raises(e.NameUnavailableError) as exc:
    await unit_client_service.update_client(
      unit_client_obj,
      {"name": unit_client_obj.name}
    )

  assert isinstance(exc.value, e.NameUnavailableError)
  assert exc.value.detail == e.NameUnavailableError.detail


# delete_client

@pytest.mark.anyio
@pytest.mark.unit
async def test_delete_client_success(
  mock_client_repo,
  mock_client_session,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.delete_project.return_value = None
  mock_client_session.commit.return_value = None

  result = await unit_client_service.delete_client(unit_client_obj)

  assert result is None

@pytest.mark.anyio
@pytest.mark.unit
async def tset_delete_client_database_integrity_error(
  mock_client_repo,
  mock_client_session,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.delete_client.return_value = None
  mock_client_session.commit.side_effect = IntegrityError(
    "stmt",
    "params",
    "db_error"
  )

  mock_client_session.rollback.return_value = None

  with pytest.raises(e.DatabaseIntegrityError) as exc:
    await unit_client_service.delete_client(unit_client_obj)

  assert isinstance(exc.value, e.DatabaseIntegrityError)
  assert exc.value == e.DatabaseIntegrityError.detail


# get_client

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_client_success(mock_client_repo, unit_client_service, unit_client_obj):
  mock_client_repo.get_by_id_and_owner.return_value = unit_client_obj

  result = await unit_client_service.get_client(
    unit_client_obj.id,
    unit_client_obj.user_id
  )

  assert result == unit_client_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_client_return_none_success(mock_client_repo, unit_client_service):
  mock_client_repo.get_by_id_and_owner.return_value = None

  with pytest.raises(e.ClientNotFoundError) as exc:
    await unit_client_service.get_client(1, 12)

  assert isinstance(exc.value, e.ClientNotFoundError)
  assert exc.value.detail == e.ClientNotFoundError.detail


# get_all_clients

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_all_clients_success(
  mock_client_repo,
  unit_client_service,
  unit_client_obj
):
  mock_client_repo.get_all_by_owner.return_value = [unit_client_obj]

  result = await unit_client_service.get_all_clients(unit_client_obj.user_id)

  assert len(result) == 1
  assert result[0] == unit_client_obj

@pytest.mark.anyio
@pytest.mark.unit
async def test_get_all_clients_return_empty_list_success(
  mock_client_repo,
  unit_client_service
):
  mock_client_repo.get_all_by_owner.return_value = []

  result = await unit_client_service.get_all_clients(11235813)

  assert len(result) == 0
  assert result == []