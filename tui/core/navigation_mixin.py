class NavigationMixin:
  def action_back_to_menu(self) -> None:
    self.app.query_one(".menu-list ListView").focus()

  def action_cursor_up(self) -> None:
    self.screen.focus_previous(".content-btn, .content-input")

  def action_cursor_down(self) -> None:
    self.screen.focus_next(".content-btn, .content-input")