from textual import on, work
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
import tui.services.user_service as service

class Logout(Vertical, NavigationMixin):
  # Setup

  BINDINGS = [
    b.QUIT,
    b.ESCAPE
  ]


  # Main methods

  def compose(self) -> ComposeResult:
    with Vertical(id="logout-box", classes="feature-box"):
      yield Label("LOGOUT", classes="feature-label")
      yield Button("> LOGOUT <", id="logout-btn", classes="content-btn")
      yield Label("", id="response-label", classes="response-label")


  # Actions

  def action_escape(self) -> None:
    menu_box = self.query("#user-menu-box").first()

    menu_box.query("Button").first().focus()


  # Widgets

  @on(Button.Pressed, "#logout-btn")
  def handle_logout(self) -> None:
    response_label = self.query_one("#response-label", Label)
    response_label.remove_class("error", "success")
    response_label.update("LOGGING OUT")

    self.logout_worker()


  # Workers

  @work(exclusive=True)
  async def logout_worker(self) -> None:
    response = await service.logout()
    response_label = self.query_one("#response-label", Label)

    if not response.ok:
      prefix = f"[{response.status}]" if response.status else ""

      response_label.add_class("error")
      response_label.update(f"{prefix} {response.detail}")

      return

    response_label.add_class("success")
    response_label.update(f"{response.status} LOGGED OUT")