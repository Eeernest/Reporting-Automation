from datetime import date
from decimal import Decimal
from unittest.mock import AsyncMock

from httpx import AsyncClient, ASGITransport
import pytest

from app.dependencies.item_dependency import get_item_service
from app.dependencies.permit_dependency import get_current_user
from app.dependencies.project_dependency import get_verified_project
from app.enums.item_enum import ItemStatus, ItemType
from app.main import app
from app.models.item_model import Item
from app.models.item_status_history_model import ItemStatusHistory
from app.repositories.item_repository import ItemRepository
from app.services.item_service import ItemService

# Integration

@pytest.fixture
def integ_item_repo(db_session):
  return ItemRepository(db_session)

@pytest.fixture
def integ_item_service(integ_item_repo, db_session):
  return ItemService(integ_item_repo, db_session)

@pytest.fixture
async def integ_item_router(integ_item_service, registered_project_obj, saved_user_obj):
  app.dependency_overrides[get_verified_project] = lambda: registered_project_obj
  app.dependency_overrides[get_current_user] = lambda: saved_user_obj
  app.dependency_overrides[get_item_service] = lambda: integ_item_service

  async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
    yield c

  app.dependency_overrides.clear()


# Unit

@pytest.fixture
def mock_item_repo():
  return AsyncMock()

@pytest.fixture
def mock_item_session():
  return AsyncMock()

@pytest.fixture
def unit_item_service(mock_item_repo, mock_item_session):
  return ItemService(mock_item_repo, mock_item_session)


# Objects

@pytest.fixture
def integ_item_obj(registered_project_obj):
  return Item(
    project_id=registered_project_obj.id,
    name="test item",
    item_type=ItemType.wardrobe,
    item_status=ItemStatus.estimation,
    value=Decimal("4600.24"),
    description="project dsecription",
  )

@pytest.fixture
async def integ_item_status_obj(integ_item_repo, integ_item_obj):
  added_item_obj = await integ_item_repo.create_item(integ_item_obj)

  return ItemStatusHistory(
    item_id=added_item_obj.id,
    item_status=added_item_obj.item_status,
    execution_date = date(2026, 10, 11)
  )

@pytest.fixture
async def registered_item_obj(
  integ_item_service,
  integ_item_obj,
  registered_project_obj
):
  return await integ_item_service.register_item(
    project_id=registered_project_obj.id,
    name=integ_item_obj.name,
    item_type=integ_item_obj.item_type,
    item_status=integ_item_obj.item_status,
    value=integ_item_obj.value,
    description=integ_item_obj.description,
    execution_date=date(2026, 10, 11)
  )

@pytest.fixture
async def registered_prev_month_item_obj(
  integ_item_service,
  integ_item_obj,
  registered_prev_month_project_obj
):
  return await integ_item_service.register_item(
    project_id=registered_prev_month_project_obj.id,
    name=integ_item_obj.name,
    item_type=integ_item_obj.item_type,
    item_status=integ_item_obj.item_status,
    value=integ_item_obj.value,
    description=integ_item_obj.description,
    execution_date=date(2026, 10, 11)
  )


@pytest.fixture
async def commited_item_status_obj(
  db_session,
  integ_item_repo,
  integ_item_status_obj
):
  added_item_status_obj = await integ_item_repo.create_status_history(integ_item_status_obj)

  await db_session.commit()

  return added_item_status_obj

@pytest.fixture
async def commited_later_item_status_obj(
  integ_item_service,
  registered_item_obj
):
  changed_item_obj = await integ_item_service.change_item_status(
    registered_item_obj,
    ItemStatus.material_ordering,
    date(2026, 10, 14)
  )

  all_status_histories = await integ_item_service.get_all_status_histories(
    changed_item_obj.id
  )

  return all_status_histories[-1]
  
@pytest.fixture
def unit_item_obj():
  return Item(
    id=122,
    project_id=123,
    name="test item",
    item_type=ItemType.wardrobe,
    item_status=ItemStatus.estimation,
    value=Decimal("4600.24"),
    description="project dsecription",
  )

@pytest.fixture
def unit_item_status_obj():
  return ItemStatusHistory(
    id=21,
    item_id=13,
    item_status=ItemType.wardrobe,
    execution_date=date.today()
  )