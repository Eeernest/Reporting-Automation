from unittest.mock import AsyncMock

import pytest

from app.repositories.analytics_repository import AnalyticsRepository
from app.services.analytics_service import AnalyticsService

# Integration

@pytest.fixture
def integ_analytics_repo(db_session):
  return AnalyticsRepository(db_session)


# Unit

@pytest.fixture
def mock_analytics_repo():
  return AsyncMock()

@pytest.fixture
def unit_analytics_service(mock_analytics_repo):
  return AnalyticsService(mock_analytics_repo)