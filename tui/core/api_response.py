from dataclasses import dataclass

@dataclass
class ApiResponse[T]:
  ok: bool
  status: int | None = None
  data: T = None
  detail: str = ""