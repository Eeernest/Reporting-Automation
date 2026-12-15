from textual import on
from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Footer, Header, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.screens.user.user_menu_screen import UserScreen

class MenuApp(App, NavigationMixin):
  # Setup

  TITLE = "Reporting Automation"

  BINDINGS = [
    b.QUIT,
    b.UP,
    b.DOWN
  ]

  SCREENS = {"user_menu": UserScreen}

  # Main methods

  def compose(self) -> ComposeResult:
    yield Header()
    with Vertical(id="menu-box"):
      yield Label("Main menu", id="title")
      yield Button("User", id="user-menu-btn")
      yield Button("Client", id="client-menu-btn")
    yield Footer()


  # Actions

  def on_mount(self) -> None:
    self.query_one("#user-menu-btn", Button).focus()
  

  # Widgets

  @on(Button.Pressed, "#user-menu-btn")
  def handle_user_menu(self) -> None:
    self.app.push_screen("user_menu")


if __name__ == "__main__":
  app = MenuApp()
  app.run()