from textual import on, work
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Input, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
import tui.services.user_service as service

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
      
      yield Input(
        placeholder="PASSWORD",
        password=True,
        id="password-input",
        classes="content-input"
      )
      
      yield Button("> REGISTER <", id="register-btn", classes="content-btn")
      yield Label("", id="response-label", classes="response-label")


  # Actions

  def action_escape(self) -> None:
    menu_box = self.query("#user-menu-box").first()

    menu_box.query("Button").first().focus()


  # Widgets

  @on(Button.Pressed, "#register-btn")
  def handle_register(self) -> None:
    username = self.query_one("#username-input", Input).value
    email = self.query_one("#email-input", Input).value
    password = self.query_one("#password-input", Input).value

    status_label = self.query_one("#response-label", Label)
    status_label.remove_class("error", "success")
    status_label.update("SENDING REQUEST")

    self.register_user_worker(username, email, password)



  # Workers

  @work(exclusive=True)
  async def register_user_worker(self, username: str, email: str, password: str) -> None:
    result = await service.register_user(username, email, password)
    status = self.query_one("#response-label", Label)

    if not result.ok:
      prefix = f"[{result.status}]" if result.status else ""

      status.add_class("error")
      status.update(f"{prefix}{result.detail}")
      return

    for input in self.query(Input):
      input.value = ""

    data = result.data

    status.add_class("success")
    status.update(f"{result.status} Registered {data.get('username')}")
