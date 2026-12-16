from textual import on
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin

class UserFeature(Vertical, NavigationMixin):
  # Setup
  
  BINDINGS = [
    b.UP,
    b.DOWN
  ]

  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="user-fature-box", classes="feature-list"):
      yield Button("Register User", id="register-user-btn", classes="feature-btn")
      yield Button("placeholder button", id="placeholder-btn", classes="feature-btn")


  # Actions

  def on_mount(self) -> None:
    self.query_one("#register-user-btn", Button).focus()


  # Widgets

  # @on(Button.Pressed, "#register-user-btn")
  # def handle_register_user(self) -> None:
  #   self.app.push_screen("register_user")

  # @on(Button.Pressed, "#back-btn")
  # def handle_back(self) -> None:
  #   self.app.pop_screen()