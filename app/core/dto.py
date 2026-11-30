from decimal import Decimal
from typing import TypedDict

# Analytics Related DTO

class ItemTypeAvgProfit(TypedDict):
  item_type: str
  items_count: int
  average_profit: Decimal | None = None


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