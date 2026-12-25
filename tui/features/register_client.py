from textual import on, work
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Input, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
import tui.geteways.client_geteway as geteway

class RegisterClient(Vertical, NavigationMixin):
  # Setup

  BINDINGS = [
    b.QUIT,
    b.ESCAPE,
    b.UP,
    b.DOWN
  ]

  # Main methods

  def compose(self) -> ComposeResult:
    with Vertical(id="register-client-box", classes="feature-box"):
      yield Label("REGISTER CLIENT", classes="feature-label")
      yield Input(placeholder="NAME", id="name-input", classes="content-input")
      yield Input(placeholder="PHONE NUMBER", id="phone-num-input", classes="content-input")
      yield Input(placeholder="EMAIL", id="email-input", classes="content-input")
      yield Input(placeholder="NOTES", id="notes-input", classes="content-input")
      yield Button("> REGISTER <", id="register-client-btn", classes="content-btn")
      yield Label("", id="response-label", classes="response-label")


  # Actions

  def action_escape(self) -> None:
    menu_box = self.query("#client-menu-box").first()

    menu_box.query("Button").first().focus()


  # Widgets

  @on(Button.Pressed, "#register-client-btn")
  def handler_register_client(self) -> None:
    name = self.query_one("#name-input", Input).value
    phone_number = self.query_one("#phone-num-input", Input).value
    email = self.query_one("#email-input", Input).value
    notes = self.query_one("#notes-input", Input).value

    if email == "":
      email = None

    if notes == "":
      notes = None

    response_label = self.query_one("#response-label", Label)
    response_label.remove_class("error", "succses")
    response_label.update("REGISTERING")

    self.register_client_worker(
      name=name,
      phone_number=phone_number,
      email=email,
      notes=notes
    )


  # Workers

  @work(exclusive=True)
  async def register_client_worker(
    self,
    name: str,
    phone_number: str,
    email: str | None = None,
    notes: str | None = None
  ) -> None:
    response = await geteway.register_client(
      name=name,
      phone_number=phone_number,
      email=email,
      notes=notes
    )

    response_label = self.query_one("#response-label", Label)

    if not response.ok:
      response_label.add_class("error")
      response_label.update(f"{response.detail}")

      return

    for input in self.query(Input):
      input.value = ""

    response_label.add_class("success")
    response_label.update("CLIENT REGISTERED")