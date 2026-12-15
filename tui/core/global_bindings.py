from textual.binding import Binding

# System

QUIT = Binding("q", "quit", "Quit", show=True)


# Navigation

ESCAPE = Binding("escape", "back", "Previous page", show=True)
UP = Binding("up", "focus_prev", "Previous", show=False)
DOWN = Binding("down", "focus_next", "Next", show=False)