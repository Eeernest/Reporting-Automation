from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.widgets import Button, Footer, Header, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.screens.user_menu_screen import UserScreen

class MenuApp(App, NavigationMixin):
  # Setup

  TITLE = "Reporting Automation"

  BINDINGS = [
    b.QUIT,
    Binding("1", "select_first", "Select first", show=False),
    Binding("2", "select_second", "Select second", show=False)
  ]

  SCREENS = {"user_menu": UserScreen}

  # Main methods

  def compose(self) -> ComposeResult:
    yield Header()
    with Horizontal(id="menu-box"):
      yield Button("[1] User", id="user-menu-btn")
      yield Button("[2] Client", id="client-menu-btn")
    yield Footer()


  # Actions

  def action_select_first(self) -> None:
    self.query_one("#user-menu-btn", Button).press()

  def action_select_second(self) -> None:
    self.query_one("#client-menu-btn", Button).press()
  

  # Widgets

  @on(Button.Pressed, "#user-menu-btn")
  def handle_user_menu(self) -> None:
    self.app.push_screen("user_menu")


if __name__ == "__main__":
  app = MenuApp()
  app.run()