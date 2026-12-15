from textual import on
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Footer, Header

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.screens.user.register_user_screen import RegisterUser

class UserScreen(Screen, NavigationMixin):
  # Setup
  
  BINDINGS = [
    b.ESCAPE,
    b.UP,
    b.DOWN
  ]

  SCREENS = {"register_user": RegisterUser}


  # Main Methods

  def compose(self) -> ComposeResult:
    yield Header()
    with Vertical(id="user-menu-box"):
      yield Button("Register User", id="register-user-btn")
      yield Button("Return to main menu", id="back-btn")
    yield Footer()


  # Actions

  def on_mount(self) -> None:
    self.query_one("#register-user-btn", Button).focus()


  # Widgets

  @on(Button.Pressed, "#register-user-btn")
  def handle_register_user(self) -> None:
    self.app.push_screen("register_user")

  @on(Button.Pressed, "#back-btn")
  def handle_back(self) -> None:
    self.app.pop_screen()