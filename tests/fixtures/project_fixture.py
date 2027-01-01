from datetime import date, timedelta
from unittest.mock import AsyncMock

from httpx import AsyncClient, ASGITransport
import pytest

from app.dependencies.client_dependency import get_verified_client
from app.dependencies.permit_dependency import get_current_user
from app.dependencies.project_dependency import get_project_service
from app.main import app
from app.models.project_model import Project
from app.repositories.project_repository import ProjectRepository
from app.services.project_service import ProjectService

# Integration

@pytest.fixture
def integ_project_repo(db_session):
  return ProjectRepository(db_session)

@pytest.fixture
def integ_project_service(integ_project_repo, db_session):
  return ProjectService(integ_project_repo, db_session)

@pytest.fixture
async def integ_project_router(
  integ_project_service,
  registered_client_obj,
  saved_user_obj
):
  app.dependency_overrides[get_project_service] = lambda: integ_project_service
  app.dependency_overrides[get_verified_client] = lambda: registered_client_obj
  app.dependency_overrides[get_current_user] = lambda: saved_user_obj

  async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
    yield c

  app.dependency_overrides.clear()


# Unit

@pytest.fixture
def mock_project_repo():
  return AsyncMock()

@pytest.fixture
def mock_project_session():
  return AsyncMock()

@pytest.fixture
def unit_project_service(mock_project_repo, mock_project_session):
  return ProjectService(mock_project_repo, mock_project_session)


# Object

@pytest.fixture
def integ_project_obj(registered_client_obj):
  return Project(
    client_id=registered_client_obj.id,
    name="project name",
    location="location 123",
    description="Description",
    est_end_date=date(2026, 1, 11),
    act_end_date=date(2026, 1, 14)
  )

@pytest.fixture
async def registered_project_obj(integ_project_service, integ_project_obj):
  return await integ_project_service.register_project(
    client_id=integ_project_obj.client_id,
    name=integ_project_obj.name,
    location=integ_project_obj.location,
    description=integ_project_obj.description,
    est_end_date=integ_project_obj.est_end_date,
    act_end_date=integ_project_obj.act_end_date
  )

@pytest.fixture
async def registered_prev_month_project_obj(
  integ_project_service,
  integ_project_obj
):
  today = date.today()
  first_of_current_month = today.replace(day=1)
  last_of_past_month = first_of_current_month - timedelta(days=1)

  integ_project_obj.act_end_date = last_of_past_month

  return await integ_project_service.register_project(
    client_id=integ_project_obj.client_id,
    name=integ_project_obj.name,
    act_end_date=integ_project_obj.act_end_date
  )

@pytest.fixture
def unit_project_obj():
  return Project(
    id=11,
    client_id=12,
    name="project name",
    location="location 123",
    description="Description",
    est_end_date=date(2026, 1, 11),
    act_end_date=date(2026, 1, 14)
  )