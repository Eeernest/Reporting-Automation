from textual import on, work
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Input, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
import tui.services.user_service as service

class Login(Vertical, NavigationMixin):
  # Setup

  BINDINGS = [
    b.QUIT,
    b.ESCAPE,
    b.UP,
    b.DOWN
  ]


  # Main methods

  def compose(self) -> ComposeResult:
    with Vertical(id="login-box", classes="feature-box"):
      yield Label("LOGIN", classes="feature-label")
      yield Input(placeholder="USERNAME", id="username-input", classes="content-input")
      
      yield Input(
        placeholder="PASSWORD",
        password=True,
        id="password-input",
        classes="content-input"
      )

      yield Button("> LOGIN <", id="login-btn", classes="content-btn")
      yield Label("", id="response-label", classes="response-label")

  
  # Actions

  def action_escape(self) -> None:
    menu_box = self.query("#user-menu-box").first()

    menu_box.query("Button").first().focus()


  # Widgets

  @on(Button.Pressed, "#login-btn")
  def handle_login(self) -> None:
    username = self.query_one("#username-input", Input).value
    password = self.query_one("#password-input", Input).value

    response_label = self.query_one("#response-label", Label)
    response_label.remove_class("error", "success")
    response_label.update("LOGGING IN")

    self.login_worker(username, password)


  # Workers

  @work(exclusive=True)
  async def login_worker(self, username: str, password: str) -> None:
    response = await service.login(username, password)
    response_label = self.query_one("#response-label", Label)

    if not response.ok:
      prefix = f"[{response.status}]" if response.status else ""

      response_label.add_class("error")
      response_label.update(f"{prefix} {response.detail}")
      return

    for input in self.query(Input):
      input.value = ""

    response_label.add_class("success")
    response_label.update(f"{response.status} LOGGED IN")