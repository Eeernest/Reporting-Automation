from decimal import Decimal

from pydantic import BaseModel

# Responses

class CalculateProjectProfitResponse(BaseModel):
  profit: Decimal