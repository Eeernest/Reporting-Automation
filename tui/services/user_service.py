from httpx import AsyncClient, HTTPStatusError, RequestError

from app.core.config import settings
from tui.core.api_result import ApiResult

# Main functions

# later on parse errors better
async def register_user(username: str, email: str, password: str) -> ApiResult:
  payload = {
    "username": username,
    "email": email,
    "password": password
  }

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/users", json=payload)
      response.raise_for_status()

      return ApiResult(
        ok=True,
        status=response.status_code,
        data=response.json()
      )

  except HTTPStatusError as err:
    return ApiResult(
      ok=False,
      status=err.response.status_code,
      detail=err.response.json().get("detail", err.response.text)
    )

  except RequestError as err:
    return ApiResult(
      ok=False,
      status=0,
      detail=f"Connection error: {err}"
    )