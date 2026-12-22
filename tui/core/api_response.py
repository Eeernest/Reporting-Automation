from dataclasses import dataclass

@dataclass
class ApiResponse[T]:
  ok: bool
  status: int
  data: T = None
  detail: str = ""