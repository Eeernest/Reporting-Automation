class NavigationMixin:
  def action_back_to_menu(self) -> None:
    self.app.query_one(".menu-list ListView").focus()