from dataclasses import dataclass

@dataclass
class ApiResult[T]:
  ok: bool
  status: int
  data: T = None
  detail: str = ""