from httpx import Request, Response

from tui.core.api_response import ApiResponse

# Main features

def parse_request_error(err_response: Request) -> ApiResponse:
  return ApiResponse(
    ok=False,
    status=None,
    detail=f"connection error: {err_response}"
  )

def parse_http_status_error(err_response: Response) -> ApiResponse:
  return ApiResponse(
    ok=False,
    status=err_response.status_code,
    detail=err_response.json().get("detail", err_response.text)
  )