from pydantic import BaseModel

import app.core.types as t

# Responses

class CalculateProjectProfitResponse(BaseModel):
  profit: t.ValidMoney