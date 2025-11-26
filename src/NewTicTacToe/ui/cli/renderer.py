from typing import Any, Dict, Optional
from NewTicTacToe.orchestration import Event

class CLIRenderer:
    """
    Responsible for rendering game state and errors to the terminal.

    Responsibilities:
    - Maintain the last known state (last_state)
    - Render board, current player, winner, and available actions
    - Render errors from failed events
    """

    def __init__(self) -> None:
        self.last_state: Optional[Dict[str, Any]] = None

    def render_state(self, event: Event) -> None:
        if event.type != "state_update":
            return
        
        state: Dict[str, Any] = event.payload
        self.last_state = state

        board = state["board"]
        current_player = state["current_player"]
        winner = state["winner"]
        actions = state.get("available_actions", {})

        print("\nBoard:")
        for row in board:
            print("|".join(cell if cell else "-" for cell in row))

        print(f"Current player: {current_player}")

        if winner:
            print(f"Winner: {winner}")
            print(f"Game over! Type 'reset' to start a new game or 'quit' to exit.")
            return
        
        if actions.get("can_place"):
            placements = actions.get("placements", [])
            print("You may place a piece at:", placements)

        if actions.get("can_move"):
            moves = actions.get("moves", [])
            moves_by_from = {}
            for fr, to in moves:
                moves_by_from.setdefault(fr, []).append(to)

            print("You may move:")
            for fr, tos in moves_by_from.items():
                print(f"\tfrom {fr} -> {tos}")

    def render_error(self, event: Event) -> None:
        if event.type != "failed":
            return
        
        print("\n[ERROR]")
        print("Reason:", event.payload.get("reason"))
        print("Event:", event.payload.get("event"))
        print("Payload:", event.payload.get("payload"))