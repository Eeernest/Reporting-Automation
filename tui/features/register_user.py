from textual import on
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Input, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin

class RegisterUser(Vertical, NavigationMixin):
  # Setup

  BINDINGS = [
    b.QUIT,
    b.ESCAPE,
    b.UP,
    b.DOWN
  ]


  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="register-user-box", classes="feature-box"):
      yield Label("Register user", classes="feature-label")
      yield Input(placeholder="USERNAME", id="username-input", classes="content-input")
      yield Input(placeholder="EMAIL", id="email-input", classes="content-input")
      yield Input(placeholder="PASSWORD", id="password-input", classes="content-input")
      yield Button("> REGISTER <", id="regsiter_btn", classes="content-btn")

  def action_escape(self) -> None:
    menu_box = self.query("#user-menu-box").first()

    menu_box.query("Button").first().focus()