import json
from pathlib import Path

from app.core.config import settings

token_file = Path.home() / settings.TOKEN_STORAGE_PATH

# Main functions

def save_tokens(token_payload: dict[str, str]) -> None:
  token_file.write_text(json.dumps(token_payload))

def load_tokens() -> dict[str, str] | None:
  if not token_file.exists():
    return

  try:
    return json.loads(token_file.read_text())

  except json.JSONDecodeError:
    return

def clear_tokens() -> None:
  token_file.unlink(missing_ok=True)