from decimal import Decimal

from pydantic import BaseModel

import app.core.types as t
from app.enums.item_enum import ItemType

# Responses

class CalculateProjectProfitResponse(BaseModel):
  profit: t.ResponseDecimal

class GetItemTypeAverageProfitResponse(BaseModel):
  item_type: ItemType | None
  items_count: int | None
  average_profit: t.ResponseDecimal | None