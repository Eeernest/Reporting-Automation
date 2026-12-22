from httpx import AsyncClient, HTTPStatusError, RequestError

from app.core.config import settings
from tui.core.api_response import ApiResponse
import tui.core.error_parser as err_parser
import tui.core.token_storage as token

# Main functions

async def register_user(username: str, email: str, password: str) -> ApiResponse:
  payload = {
    "username": username,
    "email": email,
    "password": password
  }

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/users", json=payload)
      response.raise_for_status()

      return ApiResponse(
        ok=True,
        status=response.status_code,
        data=response.json()
      )

  except RequestError as err:
    return err_parser.parse_request_error(err.request)

  except HTTPStatusError as err:
    return err_parser.parse_http_status_error(err.response)

async def login(username: str, password: str) -> ApiResponse:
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

      return ApiResponse(
        ok=True,
        status=response.status_code,
        data=response.json()
      )

  except HTTPStatusError as err:
    return ApiResponse(
      ok=False,
      status=err.response.status_code,
      detail=err.response.json().get("detail", err.response.text)
    )

  except RequestError as err:
    return ApiResponse(
      ok=False,
      status=0,
      detail=f"Connection error: {err}"
    )

async def logout() -> ApiResponse:
  token_data = token.load_tokens()

  if not token_data:
    return ApiResponse(
      ok=True,
      status=204
    )

  request = {"refresh_token": token_data["refresh_token"]}

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/logout", json=request)
      response.raise_for_status()

      return ApiResponse(
        ok=True,
        status=response.status_code
      )

  except HTTPStatusError as err:
    return ApiResponse(
      ok=False,
      status=err.response.status_code,
      detail=err.response.json().get("detail", err.response.text)
    )

  except RequestError as err:
    return ApiResponse(
      ok=False,
      status=0,
      detail=f"connection error: {err}"
    )

  finally:
    token.clear_tokens()