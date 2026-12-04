from unittest.mock import AsyncMock

from httpx import AsyncClient, ASGITransport
import pytest

from app.dependencies.analytics_dependency import get_analytics_service
from app.dependencies.permit_dependency import get_current_user
from app.dependencies.project_dependency import get_verified_project
from app.main import app
from app.repositories.analytics_repository import AnalyticsRepository
from app.services.analytics_service import AnalyticsService

# Integration

@pytest.fixture
def integ_analytics_repo(db_session):
  return AnalyticsRepository(db_session)

@pytest.fixture
def integ_analytics_service(integ_analytics_repo):
  return AnalyticsService(integ_analytics_repo)

@pytest.fixture
async def integ_analytics_router(
  integ_analytics_service,
  saved_user_obj,
  registered_project_obj
):
  app.dependency_overrides[get_analytics_service] = lambda: integ_analytics_service
  app.dependency_overrides[get_current_user] = lambda: saved_user_obj
  app.dependency_overrides[get_verified_project] = lambda: registered_project_obj

  async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
    yield c

  app.dependency_overrides.clear()


# Unit

@pytest.fixture
def mock_analytics_repo():
  return AsyncMock()

@pytest.fixture
def unit_analytics_service(mock_analytics_repo):
  return AnalyticsService(mock_analytics_repo)