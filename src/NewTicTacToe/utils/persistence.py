import json
from datetime import datetime
from NewTicTacToe.orchestration import Event

def persistence(event: Event) -> None:
    """
    Subscriber that persists game state snapshots.

    Writes a timestamped JSON line for each 'state_update' event.
    """
    if event.type != "state_update":
        return
    
    snapshot = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "state": event.payload
    }

    with open("game_state.log", "a", encoding="utf-8") as f:
        f.write(json.dumps(snapshot) + "\n")