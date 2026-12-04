from pydantic import BaseModel

import app.core.types as t
from app.enums.item_enum import ItemType

# Responses

class GetProjectProfitResponse(BaseModel):
  total_item_value: t.ResponseDecimal
  total_expense_amount: t.ResponseDecimal
  profit: t.ResponseDecimal

class GetItemTypeAverageProfitResponse(BaseModel):
  item_type: ItemType | None
  items_count: int | None
  average_profit: t.ResponseDecimal | None