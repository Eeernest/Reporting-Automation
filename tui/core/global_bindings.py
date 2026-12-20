from textual.binding import Binding

# System

QUIT = Binding("q", "quit", "Quit", show=True)


# Navigation

ESCAPE = Binding("escape", "back_to_menu", "Return to menu", show=True)
UP = Binding("up", "cursor_up", "Cursor up", show=False)
DOWN = Binding("down", "cursor_down", "Cursor down", show=False)