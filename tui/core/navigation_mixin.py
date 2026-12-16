class NavigationMixin:
  def action_back(self) -> None:
    self.app.pop_screen()

  def action_focus_prev(self) -> None:
    self.screen.focus_previous("#content-switcher Button")

  def action_focus_next(self) -> None:
    self.screen.focus_next("#content-switcher Button")