from httpx import AsyncClient, RequestError, HTTPStatusError

from app.core.config import settings
from tui.core.api_response import ApiResponse
import tui.core.error_parser as err_parser
import tui.core.token_storage as token

# Main functions

async def login(username: str, password: str) -> ApiResponse:
  checked = _check_if_logged_in(username)

  if checked:
    return checked 
  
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
        status=response.status_code
      )

  except RequestError as err:
    return err_parser.parse_request_error(err.request)

  except HTTPStatusError as err:
    return err_parser.parse_http_status_error(err.response)

async def logout() -> ApiResponse:
  loaded_tokens = token.load_tokens()

  if not loaded_tokens:
    return ApiResponse(
      ok=False,
      status=None,
      detail="Already logged out"
    )

  request = {"refresh_token": loaded_tokens["refresh_token"]}

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/logout", json=request)
      response.raise_for_status()

      return ApiResponse(
        ok=True,
        status=response.status_code,
        detail="LOGGED OUT"
      )

  except RequestError as err:
    return err_parser.parse_request_error(err.request)

  except HTTPStatusError as err:
    return err_parser.parse_http_status_error(err.response)

  finally:
    token.clear_tokens()

    


# Helper functions

def _check_if_logged_in(username: str) -> ApiResponse | None:
  loaded_tokens = token.load_tokens()

  if loaded_tokens:
    return ApiResponse(
      ok=False,
      status=None,
      detail=f"{username} is already logged in"
    )

  return