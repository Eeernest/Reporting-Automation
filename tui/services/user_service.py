from httpx import AsyncClient, HTTPStatusError, RequestError

from app.core.config import settings
from tui.core.api_result import ApiResult
import tui.services.token_service as token

# Main functions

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

async def login(username: str, password: str) -> ApiResult:
  request = {
    "username": username,
    "password": password
  }

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/login", data=request)
      response.raise_for_status()

      token_data = response.json()

      token_payload = {
        "access_token": token_data["access_token"],
        "refresh_token": token_data["refresh_token"],
        "token_type": token_data["token_type"]
      }

      token.save_tokens(token_payload)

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

async def logout() -> ApiResult:
  token_data = token.load_tokens()

  if not token_data:
    return ApiResult(
      ok=True,
      status=204
    )

  request = {"refresh_token": token_data["refresh_token"]}

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/logout", json=request)
      response.raise_for_status()

      return ApiResult(
        ok=True,
        status=response.status_code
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
      detail=f"connection error: {err}"
    )

  finally:
    token.clear_tokens()