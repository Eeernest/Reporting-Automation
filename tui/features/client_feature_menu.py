from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin

class ClientFeature(Vertical, NavigationMixin):
  # Setup

  BINDING = [
    b.UP,
    b.DOWN
  ]


  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="client-feature-box", classes="feature-list"):
      yield Button("Register Client", id="register-client-btn", classes="feature-btn")
      yield Button("Placeholder button", id="placeholder-btn", classes="feature-btn")


  # Actions

  # def on_mount(self) -> None:
  #   self.query_one("#register-client-btn", Button).focus()