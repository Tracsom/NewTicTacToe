from tkinter import messagebox
from typing import Any, Dict, TYPE_CHECKING
from NewTicTacToe.orchestration import Event
from .board_view import BoardView

if TYPE_CHECKING:
    from .handlers import GUIHandlers

class GUIRenderers:
    """
    Renderers for orchestrator events:
    - state_update -> update board, highlights, enable/disable
    - failed -> error popup
    """

    def __init__(self, board_view: BoardView, handlers: "GUIHandlers"):
        self.board_view = board_view
        self.handlers = handlers

    def render_state(self, event: Event) -> None:
        if event.type != "state_update":
            return
        
        state: Dict[str, Any] = event.payload
        self.handlers.update_state(state)

        board = state["board"]
        actions = state.get("available_actions", {})

        # Update board text
        for r, row in enumerate(board):
            for c, cell in enumerate(row):
                self.board_view.set_text((r, c), cell if cell else "-")

        # Reset all styles first
        self.board_view.reset_styles()

        # Highlight legal placements
        if actions.get("can_place"):
            placements = actions.get("placements", [])
            self.board_view.highlight_coords(placements, "lightgreen")

        # Highlight legal movement sources
        if actions.get("can_move"):
            moves = actions.get("moves", [])
            legal_froms = {fr for fr, _ in moves}
            self.board_view.highlight_coords(legal_froms, "lightblue")

            # If a source is selected, highlight its destinations
            if self.handlers.selected is not None:
                fr = self.handlers.selected
                legal_tos = [to for f, to in moves if f == fr]
                self.board_view.highlight_coords(legal_tos, "yellow")

        # Disable input if game is over
        self.board_view.set_enabled(state.get("winner") is None)

    def render_error(self, event: Event) -> None:
        if event.type != "failed":
            return
        
        messagebox.showerror(
            "Error",
            f"Reason: {event.payload.get('reason')}\n"
            f"Event: {event.payload.get('event')}\n"
            f"Payload: {event.payload.get('payload')}\n"
        )