from typing import Any, Dict, Optional, Tuple
from NewTicTacToe.orchestration import Event

Coord = Tuple[int, int]

class GUIHandlers:
    """
    Encapsulates GUI input logic:
    - interprets clicks based on available_actions
    - publishes place_piece / move_piece / reset_game events
    """

    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
        self.state: Optional[Dict[str, Any]] = None
        self.selected: Optional[Coord] = None

    def update_state(self, state: Dict[str, Any]) -> None:
        """Store the latest state and clear selection if game is over."""
        self.state = state
        if state.get("winner") is not None:
            self.selected = None

    def on_reset(self) -> None:
        """Publish a reset event and clear selection."""
        self.selected = None
        self.orchestrator.publish(Event("reset_game", {}))

    def on_click(self, row: int, col: int) -> None:
        """Interpret a click based on available actions."""
        if self.state is None:
            return

        actions = self.state.get("available_actions", {})
        can_place = actions.get("can_place", False)
        can_move = actions.get("can_move", False)

        coord = (row, col)

        if can_place:
            self._handle_placement(coord, actions)
            return

        if can_move:
            self._handle_movement(coord, actions)
            return
        
    def _handle_placement(self, coord: Coord, actions: Dict[str, Any]) -> None:
        """Handle placement clicks."""
        placements = actions.get("placements", [])
        if coord not in placements:
            return
        
        try:
            self.orchestrator.publish(Event("place_piece", {"coord": coord}))
        except Exception as e:
            self.orchestrator.publish(Event.from_error(
                error=e,
                event_type="gui_place",
                payload={"coord": coord},
                subscriber="GUIHandlers._handle_placement"
            ))

    def _handle_movement(self, coord: Coord, actions: Dict[str, Any]) -> None:
        """Handle movement clicks (two-phase selection)."""
        moves = actions.get("moves", [])
        legal_froms = {fr for fr, _ in moves}

        # First click: select source
        if self.selected is None:
            if coord not in legal_froms:
                return
            self.selected = coord
            return
        
        # Second click: select destination
        fr = self.selected
        legal_tos = {to for f, to in moves if f == fr}

        if coord not in legal_tos:
            return
        
        to = coord
        self.selected = None

        try:
            self.orchestrator.publish(Event("move_piece", {"from": fr, "to": to}))
        except Exception as e:
            self.orchestrator.publish(Event.from_error(
                error=e,
                event_type="gui_move",
                payload={"from": fr, "to": to},
                subscriber="GUIHandlers._handle_movement"
            ))