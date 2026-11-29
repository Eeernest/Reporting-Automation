import pytest

from app.repositories.analytics_repository import AnalyticsRepository

# Integration

@pytest.fixture
def integ_analytics_repo(db_session):
  return AnalyticsRepository(db_session)