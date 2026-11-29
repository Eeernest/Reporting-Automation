from typing import Annotated

from fastapi import Depends

from app.db.database import SessionDep
from app.repositories.analytics_repository import AnalyticsRepository
from app.services.analytics_service import AnalyticsService

# Main Functions

def get_analytics_service(session: SessionDep):
  analytics_repo = AnalyticsRepository(session)

  return AnalyticsService(analytics_repo)


# Alias Variables

AnalyticsServiceDep = Annotated[AnalyticsService, Depends(get_analytics_service)]