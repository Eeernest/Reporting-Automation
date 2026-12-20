from textual.app import ComposeResult
from textual.containers import Center, Middle
from textual.widgets import Label

class StarterFeature(Center):
  def compose(self) -> ComposeResult:
    with Middle(classes="feature-box"):
      yield Label("SELECT FEATURE FROM MENU ONE THE LEFT", classes="feature-label")