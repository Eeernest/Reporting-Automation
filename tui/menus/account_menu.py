from textual import on
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Label, ListItem, ListView, Static

from tui.features.login import Login
from tui.features.logout import Logout
from tui.features.register_user import RegisterUser
from tui.features.starter_feature import StarterFeature
import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin

class AccountMenu(Horizontal, NavigationMixin):
  # Setup
  
  BINDINGS = [
    b.QUIT,
  ]

  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="acc-menu-list", classes="menu-list"):
      yield Label("ACCOUNT MENU", classes="menu-label")
      yield ListView(
        ListItem(Label("REGISTER USER"), id="register-user-item"),
        ListItem(Label("LOGIN"), id="login-item"),
        ListItem(Label("LOGOUT"), id="logout-item"),
        ListItem(Label("PLACEHOLDER"), id="placeholder-item"),
        id="acc-feature-list"
      )

    with Vertical(id="feature"):
      yield StarterFeature()


  # Actions

  def on_mount(self) -> None:
    self.query_one("#acc-feature-list", ListView).focus()


  # Widgets

  @on(ListView.Selected, "#acc-feature-list")
  def open_selected_feature(self, event: ListView.Selected) -> None:
    feature = self.query_one("#feature", Vertical)

    feature.remove_children()

    if event.item.id == "register-user-item":
      form = RegisterUser()
      feature.mount(form)

      self.call_after_refresh(lambda: form.query("Input").first().focus())

    if event.item.id == "login-item":
      form = Login()
      feature.mount(form)

      self.call_after_refresh(lambda: form.query("Input").first().focus())

    if event.item.id == "logout-item":
      form = Logout()
      feature.mount(form)

      self.call_after_refresh(lambda: form.query("Button").first().focus())

    if event.item.id == "placeholder-item":
      feature.mount(Static("WORK IN PROGRESS"))