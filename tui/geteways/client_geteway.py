from httpx import AsyncClient, RequestError, HTTPStatusError

from app.core.config import settings
from tui.core.api_response import ApiResponse
import tui.core.error_parser as err_parser
import tui.core.token_storage as token

# Main funcions

async def register_client(
  name: str,
  phone_number: str,
  email: str | None = None,
  notes: str | None = None
) -> ApiResponse:
  loaded_tokens = token.load_tokens()

  # Later on build for it reusable funcion
  if not loaded_tokens:
    return ApiResponse(
      ok=False,
      status=None,
      detail="USER LOGGED OUT"
    )

  access_token = loaded_tokens["access_token"]
  
  headers = {"Authorization": f"Bearer {access_token}"}

  request = {
    "name": name,
    "phone_number": phone_number,
    "email": email,
    "notes": notes 
  }

  try:
    async with AsyncClient(base_url=settings.APP_URL, timeout=10.0) as c:
      response = await c.post("/clients", headers=headers, json=request)
      response.raise_for_status()

      return ApiResponse(
        ok=True,
        status=response.status_code,
        data=response.json(),
        detail="CLIENT REGISTERED"
      )

  except RequestError as err:
    return err_parser.parse_request_error(err.request)

  except HTTPStatusError as err:
    return err_parser.parse_http_status_error(err.response)