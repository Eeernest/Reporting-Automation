from fastapi import APIRouter, status

from app.dependencies.analytics_dependency import AnalyticsServiceDep
from app.dependencies.project_dependency import VerifiedProjectDep
import app.schemas.analytics_schema as s

router = APIRouter()

@router.get(
  "/projects/{project_id}/analytics",
  response_model=s.CalculateProjectProfitResponse,
  status_code=status.HTTP_200_OK
)
async def calculate_project_profit(
  project: VerifiedProjectDep,
  service: AnalyticsServiceDep
):
  return await service.calculate_project_profit(project_id=project.id)