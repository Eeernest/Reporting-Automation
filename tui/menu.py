from textual import on
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.widgets import Button, ContentSwitcher, Footer, Header

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.features.client_feature_menu import ClientFeature
from tui.features.user_feature_menu import UserFeature

class MenuApp(App, NavigationMixin):
  # Setup

  TITLE = "Reporting Automation"

  CSS_PATH = "style.tcss"

  BINDINGS = [
    b.QUIT,
    b.UP,
    b.DOWN,
    Binding("1", "select_first", "Select first", show=False),
    Binding("2", "select_second", "Select second", show=False)
  ]

  # Main methods

  def compose(self) -> ComposeResult:
    yield Header()

    with Horizontal(id="top-nav", classes="top-nav"):
      yield Button("[1] USER", id="user-menu-btn", classes="top-nav-btn")
      yield Button("[2] CLIENT", id="client-menu-btn", classes="top-nav-btn")

    with ContentSwitcher(initial="user-menu", id="content-switcher"):
      yield UserFeature(id="user-menu")
      yield ClientFeature(id="client-menu")

    yield Footer()


  # Actions

  def on_mount(self) -> None:
    for button in self.query("#top-nav Button"):
      button.can_focus = False

    self.query_one(".feature-list").border_title = "Feature"

    self.query_one("#user-menu-btn").add_class("selected")

  def action_select_first(self) -> None:
    self.query_one("#user-menu-btn", Button).press()

  def action_select_second(self) -> None:
    self.query_one("#client-menu-btn", Button).press()
  

  # Widgets

  @on(Button.Pressed, ".top-nav-btn")
  def handle_top_nav(self, event: Button.Pressed) -> None:
    for button in self.query(".top-nav-btn"):
      button.remove_class("selected")

    event.button.add_class("selected")

  @on(Button.Pressed, "#user-menu-btn")
  def handle_user_menu(self) -> None:
    switcher = self.query_one("#content-switcher", ContentSwitcher)
    switcher.current = "user-menu"

  @on(Button.Pressed, "#client-menu-btn")
  def handle_client_menu(self) -> None:
    switcher = self.query_one("#content-switcher", ContentSwitcher)
    switcher.current = "client-menu"


if __name__ == "__main__":
  app = MenuApp()
  app.run()