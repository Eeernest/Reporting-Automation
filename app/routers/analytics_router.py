from fastapi import APIRouter, status

from app.dependencies.analytics_dependency import AnalyticsServiceDep
from app.dependencies.permit_dependency import CurrentUserDep
from app.dependencies.project_dependency import VerifiedProjectDep
import app.schemas.analytics_schema as s

router = APIRouter()

@router.get(
  "/clients/{client_id}/projects/{project_id}/project-profit",
  response_model=s.GetProjectProfitResponse,
  status_code=status.HTTP_200_OK
)
async def get_project_profit(
  project: VerifiedProjectDep,
  service: AnalyticsServiceDep
):
  return await service.get_project_profit(project_id=project.id)

# @router.get(
#     "/analytics/prev-month-projects-profit",
#     response_model=list[s.GetPrevMonthProjectsProfitResponse],
#     status_code=status.HTTP_200_OK
# )
# async def get_prev_month_projects_profit(
#   user: CurrentUserDep,
#   service: AnalyticsServiceDep
# ):
#   return await service.get_prev_month_projects_profit(user.id)

# @router.get(
#   "/analytics/item-type-avg-profit",
#   response_model=list[s.GetItemTypeAvgProfitResponse],
#   status_code=status.HTTP_200_OK
# )
# async def get_item_type_avg_profit(
#   user: CurrentUserDep,
#   service: AnalyticsServiceDep
# ):
#   return await service.get_item_status_avg_profit(user.id)

# @router.get(
#   "/analytics/item-type-avg-status-duration",
#   response_model=list[s.GetItemTypeAvgStatusDurationResponse],
#   status_code=status.HTTP_200_OK
# )
# async def get_item_type_avg_status_duration(
#   user: CurrentUserDep,
#   service: AnalyticsServiceDep
# ):
#   return await service.get_item_type_avg_status_duration(user.id)

# @router.get(
#   "/analytics/prev-month-avg-item-type-status-duration",
#   response_model=list[s.GetItemTypeAvgStatusDurationResponse],
#   status_code=status.HTTP_200_OK
# )
# async def get_prev_month_avg_item_type_status_duration(
#   user: CurrentUserDep,
#   service: AnalyticsServiceDep
# ):
#   return await service.get_prev_month_avg_item_type_status_duration(user.id)