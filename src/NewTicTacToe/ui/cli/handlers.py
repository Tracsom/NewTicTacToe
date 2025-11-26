from typing import Any, Dict, Optional, Tuple
from NewTicTacToe.orchestration import Event

Coord = Tuple[int, int]

class CLIHandlers:
    """
    Handles CLI input commands.

    Responsibilities
    - interpret user commands (place/move/reset/quit)
    - validate legality using available_actions
    - request coordinates when needed
    - publish events to orchestrator
    """

    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def handle_command(self, raw_cmd: str, state: Optional[Dict[str, Any]]) -> bool:
        """
        Handle a single CLI command.
        Returns False if the CLI loop should exit.
        """
        if raw_cmd == "":
            return True
        
        cmd = raw_cmd.lower()

        if cmd == "quit":
            return False
        
        if cmd == "reset":
            self._publish_reset()
            return True
        
        if state is None:
            print("No game state available yet.")
            return True
        
        actions = state.get("available_actions", {})

        if cmd == "place":
            if not actions.get("can_place"):
                print("You cannot place a piece right now.")
                return True
            self._handle_place(actions)
            return True
        
        if cmd == "move":
            if not actions.get("can_move"):
                print("You cannot move a piece right now.")
                return True
            self._handle_move(actions)
            return True
        
        print(f"Unknown command: {cmd}")
        return True
    
    def _handle_place(self, actions: Dict[str, Any]) -> None:
        placements = actions.get("placements", [])
        print(f"Legal placements: {placements}")

        coord = self._ask_for_coord("Enter placement coordinate (row,col): ")
        if coord is None:
            print("Invalid coordinate.")
            return
        
        if coord not in placements:
            print("Illegal placement.")
            return
        
        try:
            self.orchestrator.publish(Event("place_piece", {"coord": coord}))
        except Exception as e:
            self.orchestrator.publish(Event.from_error(
                error=e,
                event_type="cli_place",
                payload={"coord": coord},
                subscriber="CLIHandlers._handle_place"
            ))

    def _handle_move(self, actions: Dict[str, Any]) -> None:
        moves = actions.get("moves", [])
        legal_froms = {fr for fr, _ in moves}

        print(f"Legal move sources: {sorted(legal_froms)}")

        fr = self._ask_for_coord("Select piece to move (row,col): ")
        if fr is None or fr not in legal_froms:
            print("Illegal source coordinate.")
            return
        
        legal_tos = {to for f, to in moves if f == fr}
        print(f"Legal destinations from {fr}: {sorted(legal_tos)}")

        to = self._ask_for_coord("Select destination (row,col): ")
        if to is None or to not in legal_tos:
            print("Illegal destination.")
            return
        
        try:
            self.orchestrator.publish(Event("move_piece", {"from": fr, "to": to}))
        except Exception as e:
            self.orchestrator.publish(Event.from_error(
                error=e,
                event_type="cli_move",
                payload={"from": fr, "to": to},
                subscriber="CLIHandlers._handle_move"
            ))

    def _publish_reset(self) -> None:
        try:
            self.orchestrator.publish(Event("reset_game", {}))
        except Exception as e:
            self.orchestrator.publish(Event.from_error(
                error=e,
                event_type="cli_reset",
                payload={},
                subscriber="CLIHandlers._publish_reset"
            ))

    def _ask_for_coord(self, prompt: str) -> Optional[Coord]:
        raw = input(prompt).strip()
        try:
            r_str, c_str = raw.split(",")
            return int(r_str), int(c_str)
        except Exception:
            return None