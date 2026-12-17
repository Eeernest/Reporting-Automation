from textual import on
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, ContentSwitcher

from tui.contents.register_user_content import RegisterUser
import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin

class UserMenu(Horizontal, NavigationMixin):
  # Setup
  
  BINDINGS = [
    b.UP,
    b.DOWN
  ]

  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="user-menu-box", classes="feature-list"):
      yield Button("Register User", id="register-user-btn", classes="feature-btn")
      yield Button("placeholder button", id="placeholder-btn", classes="feature-btn")

    with ContentSwitcher(id="user-content-switcher"):
      yield RegisterUser(id="register-user-content")


  # Actions

  def on_mount(self) -> None:
    self.query_one("#register-user-btn", Button).focus()


  # Widgets

  @on(Button.Pressed, "#register-user-btn")
  def handle_register_user(self) -> None:
    switcher = self.query_one("#user-content-switcher", ContentSwitcher)
    switcher.current = "register-user-content"

  # @on(Button.Pressed, "#back-btn")
  # def handle_back(self) -> None:
  #   self.app.pop_screen()