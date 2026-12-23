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

      username = response.json().get("username")

      return ApiResponse(
        ok=True,
        status=response.status_code,
        data=response.json(),
        detail=f"{username} REGISTERED"
      )

  except RequestError as err:
    return err_parser.parse_request_error(err.request)

  except HTTPStatusError as err:
    return err_parser.parse_http_status_error(err.response)