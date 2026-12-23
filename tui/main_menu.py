from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal
from textual.widgets import Button, Footer, Header, Label

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.menus.client_menu import ClientFeature
from tui.menus.account_menu import AccountMenu

class MainMenu(App, NavigationMixin):
  # Setup

  TITLE = "Reporting Automation"

  CSS_PATH = "style.tcss"

  BINDINGS = [
    b.QUIT,
    Binding("1", "select_first", "Select first", show=False),
    Binding("2", "select_second", "Select second", show=False)
  ]

  # Main methods

  def compose(self) -> ComposeResult:
    yield Header()

    with Horizontal(id="top-nav", classes="top-nav"):
      yield Button("[1] ACCOUNT", id="acc-menu-btn", classes="top-nav-btn")
      yield Button("[2] CLIENT", id="client-menu-btn", classes="top-nav-btn")
      yield Label("", id="auth-status-label", classes="auth-status-label")

    with Horizontal(id="main-workspace", classes="main-workspace"):
      with Container(id="menu", classes="menu"):
        yield AccountMenu()

    yield Footer()


  # Actions

  def on_mount(self) -> None:
    for button in self.query("#top-nav Button"):
      button.can_focus = False

    self.query_one("#acc-menu-btn").add_class("selected")

  def action_select_first(self) -> None:
    self.query_one("#acc-menu-btn", Button).press()

  def action_select_second(self) -> None:
    self.query_one("#client-menu-btn", Button).press()
  

  # Widgets

  @on(Button.Pressed, ".top-nav-btn")
  def handle_top_nav(self, event: Button.Pressed) -> None:
    for button in self.query(".top-nav-btn"):
      button.remove_class("selected")

    event.button.add_class("selected")

  @on(Button.Pressed, "#acc-menu-btn")
  def open_user_menu(self) -> None:
    menu = self.query_one("#menu", Container)
    menu.remove_children()
    menu.mount(AccountMenu())

  @on(Button.Pressed, "#client-menu-btn")
  def open_client_menu(self) -> None:
    menu = self.query_one("#menu", Container)
    menu.remove_children()
    menu.mount(ClientFeature())
    

if __name__ == "__main__":
  app = MainMenu()
  app.run()