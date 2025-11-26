from tkinter import Button
from typing import List, Tuple, Iterable

Coord = Tuple[int, int]

class BoardView:
    """
    Visual representation of the game board.

    Responsible for:
    - creating the 3x3 grid of buttons
    - updating labels
    - enabling/disabling buttons
    - applying simple highlighting
    """

    def __init__(self, root, rows: int = 3, cols: int = 3):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.buttons: List[List[Button]] = []

    def build(self, on_click) -> None:
        """Create the grid of buttons and attach click handlers."""
        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = Button(
                    self.root,
                    text="-",
                    width=5,
                    height=2,
                    command=lambda r=r, c=c: on_click(r, c)
                )
                btn.grid(row=r, column=c)
                row_btns.append(btn)
            self.buttons.append(row_btns)

    def set_text(self, coord: Coord, text: str) -> None:
        """Update the text of a single board cell."""
        r, c = coord
        self.buttons[r][c].config(text=text)

    def set_enabled(self, enabled: bool) -> None:
        """Enable or disable all board buttons."""
        state = "normal" if enabled else "disabled"
        for row in self.buttons:
            for btn in row:
                btn.config(state=state)

    def reset_styles(self) -> None:
        """Reset background color of all buttons to default."""
        default_bg = self.root.cget("bg")
        for row in self.buttons:
            for btn in row:
                btn.config(bg=default_bg)

    def highlight_coords(self, coords: Iterable[Coord], color: str) -> None:
        """Highlight specific coordinates with a given color."""
        for r, c in coords:
            self.buttons[r][c].config(bg=color)