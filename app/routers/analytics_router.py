from fastapi import APIRouter, status

from app.dependencies.analytics_dependency import AnalyticsServiceDep
from app.dependencies.permit_dependency import CurrentUserDep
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

@router.get(
  "/analytics",
  response_model=list[s.GetItemTypeAverageProfitResponse],
  status_code=status.HTTP_200_OK
)
async def get_item_type_average_profit(
  user: CurrentUserDep,
  service: AnalyticsServiceDep
):
  return await service.get_item_status_avg_profit(user.id)