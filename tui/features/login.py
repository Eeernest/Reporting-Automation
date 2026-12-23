from textual import on, work
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Input, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
import tui.geteways.auth_geteway as geteway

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
    response = await geteway.login(username, password)
    
    auth_status_label = self.app.query_one("#auth-status-label", Label)
    response_label = self.query_one("#response-label", Label)

    if not response.ok:
      response_label.add_class("error")
      response_label.update(f"{response.detail}")

      return

    for input in self.query(Input):
      input.value = ""

    
    auth_status_label.add_class("logged-in")
    auth_status_label.update("LOGGED IN")

    response_label.add_class("success")
    response_label.update("LOGGED IN")