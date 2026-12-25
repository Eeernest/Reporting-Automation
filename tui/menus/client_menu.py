from textual import on
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Label, ListItem, ListView, Static

import tui.core.global_bindings as b
from tui.core.navigation_mixin import NavigationMixin
from tui.features.register_client import RegisterClient
from tui.features.starter_feature import StarterFeature

class ClientMenu(Horizontal, NavigationMixin):
  # Setup

  BINDINGS = [b.QUIT]


  # Main Methods

  def compose(self) -> ComposeResult:
    with Vertical(id="client-menu-list", classes="menu-list"):
      yield Label("CLIENT MENU", classes="menu-label")
      yield ListView(
        ListItem(Label("REGISTER CLIENT"), id="register-client-item"),
        ListItem(Label("PLACEHOLDER"), id="placeholder-item"),
        id="client-feature-list"
      )

    with Vertical(id="feature"):
      yield StarterFeature()


  # Actions 

  def on_mount(self) -> None:
    self.query_one("#client-feature-list", ListView).focus()


  # Widgets

  @on(ListView.Selected, "#client-feature-list")
  def open_selected_feature(self, event: ListView.Selected) -> None:
    feature = self.query_one("#feature", Vertical)

    feature.remove_children()

    if event.item.id == "register-client-item":
      form = RegisterClient()
      feature.mount(form)

      self.call_after_refresh(lambda: form.query("Input").first().focus())

    if event.item.id == "placeholder-item":
      feature.mount(Static("WORK IN PROGRESS"))