from decimal import Decimal
from typing import TypedDict

# Analytics Related DTO

class ProjectProfit(TypedDict):
  total_item_value: Decimal
  total_expense_amount: Decimal
  profit: Decimal

class PrevMonthProjectProfit(TypedDict):
  id: int
  name: str
  total_item_value: Decimal
  total_expense_amount: Decimal
  profit: Decimal

class ItemTypeAvgProfit(TypedDict):
  item_type: str
  items_count: int
  average_profit: Decimal

class ItemTypeAvgStatusDuration(TypedDict):
  item_type: str
  item_status: str
  average_status_duration: Decimal


# Security Related DTO

class AccessTokenPayload(TypedDict):
  iss: str
  sub: str
  role: str
  aud: str
  iat: int
  exp: int
  jti: str

class RefreshTokenPayload(TypedDict):
  iss: str
  sub: str
  aud: str
  iat: int
  exp: int
  jti: str