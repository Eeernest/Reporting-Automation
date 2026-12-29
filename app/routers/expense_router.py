from fastapi import APIRouter, status

from app.dependencies.expense_dependency import ExpenseServiceDep, VerifiedExpenseDep
from app.dependencies.project_dependency import VerifiedProjectDep
import app.schemas.expense_schema as s

router = APIRouter()

@router.post(
  "/clients/{client_id}/projects/{project_id}/expenses",
  response_model=s.RegisterExpenseResponse,
  status_code=status.HTTP_201_CREATED
)
async def register_expense(
  project: VerifiedProjectDep,
  request: s.RegisterExpenseRequest,
  service: ExpenseServiceDep,
  item_id: int | None = None
):
  return await service.register_expense(
    project_id=project.id,
    expense_type=request.expense_type,
    item_id=item_id,
    amount=request.amount
  )

@router.get(
  "/projects/{project_id}/expenses/{expense_id}",
  response_model=s.GetExpenseResponse,
  status_code=status.HTTP_200_OK
)
async def get_expense(
  expense: VerifiedExpenseDep
):
  return expense

@router.get(
  "/clients/{client_id}/projects/{project_id}/expenses",
  response_model=list[s.GetExpenseResponse],
  status_code=status.HTTP_200_OK
)
async def list_expenses(
  project: VerifiedProjectDep,
  service: ExpenseServiceDep,
  item_id: int | None = None
):
  return await service.list_expenses(
    project_id=project.id,
    item_id=item_id
  )

# @router.get(
#   "/projects/{project_id}/expenses",
#   response_model=list[s.GetExpenseResponse],
#   status_code=status.HTTP_200_OK
# )
# async def get_all_expenses(
#   project: VerifiedProjectDep,
#   service: ExpenseServiceDep
# ):
#   return await service.get_all_expenses(project_id=project.id)

# @router.patch(
#   "/projects/{project_id}/expenses/{expense_id}",
#   response_model=s.UpdateExpenseResponse,
#   status_code=status.HTTP_200_OK
# )
# async def update_expesnse(
#   expense: VerifiedExpenseDep,
#   request: s.UpdateExpenseRequest,
#   service: ExpenseServiceDep
# ):
#   return await service.update_expense(
#     expense_obj=expense,
#     update_data=request.model_dump(exclude_unset=True)
#   )

# @router.delete(
#   "/projects/{project_id}/expenses/{expense_id}",
#   status_code=status.HTTP_204_NO_CONTENT
# )
# async def delete_expense(
#   expense: VerifiedExpenseDep,
#   service: ExpenseServiceDep
# ):
#   return await service.delete_expense(expense)