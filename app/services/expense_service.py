from decimal import Decimal
from typing import Any

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

import app.core.exceptions as e
from app.enums.expense_enum import ExpenseType
from app.models.expense_model import Expense
from app.repositories.expense_repository import ExpenseRepository

class ExpenseService:
  def __init__(self, expense_repo: ExpenseRepository, session: AsyncSession):
    self.expense_repo = expense_repo
    self.session = session

  # Main Methods

  async def register_expense(
    self,
    project_id: int,
    expense_type: ExpenseType,
    item_id: int | None = None,
    amount: Decimal | None = None    
  ) -> Expense:
    expense_obj = Expense(
      project_id=project_id,
      item_id=item_id,
      expense_type=expense_type,
      amount=amount
    )

    added_expense_obj = await self._create_expense_or_raise(expense_obj)

    await self._commit_expense_or_raise(added_expense_obj)

    return added_expense_obj

  async def get_expense(
    self,
    expense_id: int,
    project_id: int,
    user_id: int,
    item_id: int | None = None
  ) -> Expense:
    return await self._get_expense_or_raise(
      expense_id=expense_id,
      project_id=project_id,
      user_id=user_id,
      item_id=item_id
    )

  async def list_expenses(
    self,
    project_id: int,
    item_id: int | None = None
  ) -> list[Expense]:
    return await self.expense_repo.list_expenses_for_user(project_id, item_id)

  async def update_expense(
    self,
    expense_obj: Expense,
    update_data: dict[str, Any]
  ) -> Expense:
    updated_expense_obj = self._update_expense_or_raise(expense_obj, update_data)

    await self._commit_expense_or_raise(updated_expense_obj)

    return updated_expense_obj

  async def delete_expense(self, expense_obj: Expense) -> None:
    await self.expense_repo.delete_expense(expense_obj)

    await self._commit_expense_or_raise(expense_obj=None)


  # Helper Methods

  # expense_repo

  async def _get_expense_or_raise(
    self,
    expense_id: int,
    project_id: int,
    user_id: int,
    item_id: int | None = None
  ) -> Expense:
    expense_obj = await self.expense_repo.get_by_id_for_user(
      expense_id=expense_id,
      project_id=project_id,
      user_id=user_id,
      item_id=item_id
    )

    if not expense_obj:
      raise e.ExpenseNotFoundError()

    return expense_obj


  # expense_repo and session

  async def _create_expense_or_raise(self, expense_obj: Expense) -> Expense:
    try:
      return await self.expense_repo.create_expense(expense_obj)

    except IntegrityError as exc:
      await self.session.rollback()

      raise e.DatabaseIntegrityError() from exc


  # session

  async def _commit_expense_or_raise(self, expense_obj: Expense | None = None) -> None:
    try:
      await self.session.commit()

      if expense_obj:
        await self.session.refresh(expense_obj)

    except IntegrityError as exc:
      await self.session.rollback()

      raise e.DatabaseIntegrityError() from exc


  # Object

  def _update_expense_or_raise(
    self,
    expense_obj: Expense,
    update_data: dict[str, Any]
  ) -> Expense:
    if not update_data:
      raise e.NoFieldProvidedError()

    for field, value in update_data.items():
      setattr(expense_obj, field, value)

    return expense_obj