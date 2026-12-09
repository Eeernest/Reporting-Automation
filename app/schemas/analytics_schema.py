from pydantic import BaseModel

import app.core.types as t
from app.enums.item_enum import ItemStatus, ItemType

# Responses

class GetProjectProfitResponse(BaseModel):
  total_item_value: t.ResponseDecimal
  total_expense_amount: t.ResponseDecimal
  profit: t.ResponseDecimal

class GetPrevMonthProjectsProfitResponse(BaseModel):
  id: int
  name: t.ValidProjectName
  total_item_value: t.ResponseDecimal
  total_expense_amount: t.ResponseDecimal
  profit: t.ResponseDecimal

class GetItemTypeAvgProfitResponse(BaseModel):
  item_type: ItemType | None
  items_count: int | None
  average_profit: t.ResponseDecimal | None

class GetItemTypeAvgStatusDurationResponse(BaseModel):
  item_type: ItemType
  item_status: ItemStatus
  average_status_duration: t.ResponseDecimal