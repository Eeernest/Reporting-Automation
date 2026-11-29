from datetime import date

from pydantic import BaseModel

import app.core.types as t
from app.enums.item_enum import ItemStatus, ItemType

# Requests

class RegisterItemRequest(BaseModel):
  name: t.ValidItemName
  item_type: ItemType
  item_status: ItemStatus
  value: t.ValidMoney | None = None
  description: t.ValidItemDescription | None = None
  execution_date: date | None = None

class ChangeItemStatusRequest(BaseModel):
  item_status: ItemStatus
  execution_date: date | None = None

class UpdateItemRequest(BaseModel):
  name: t.ValidItemName | None = None
  item_type: ItemType | None = None
  value: t.ValidMoney | None = None
  description: t.ValidItemDescription | None = None

class UpdateStatusHistoryRequest(BaseModel):
  item_status: ItemStatus | None = None
  execution_date: date | None = None

# Responses

class RegisterItemResponse(BaseModel):
  id: int
  project_id: int
  name: t.ValidItemName

class GetItemResponse(BaseModel):
  id: int
  project_id: int
  name: t.ValidItemName
  item_type: ItemType
  item_status: ItemStatus
  value: t.ValidMoney | None
  description: t.ValidItemDescription | None

class GetStatusHistoryResponse(BaseModel):
  id: int
  item_id: int
  item_status: ItemStatus
  execution_date: date

class ChangeItemStatusResponse(BaseModel):
  id: int
  name: t.ValidItemName
  item_status: ItemStatus

class UpdateItemResponse(BaseModel):
  id: int
  project_id: int
  name: t.ValidItemName | None
  item_type: ItemType | None
  value: t.ValidMoney | None
  description: t.ValidItemDescription | None

class UpdateStatusHistoryResponse(BaseModel):
  id: int
  item_id: int
  item_status: ItemStatus
  execution_date: date