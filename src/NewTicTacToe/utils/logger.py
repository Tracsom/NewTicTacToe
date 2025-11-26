from datetime import datetime
from NewTicTacToe.orchestration import Event

def logger(event: Event) -> None:
    """
    Simple event logger subscriber.

    Logs:
        - timestamp
        - event type
        - event payload (serialized)
    """
    timestamp = datetime.now().isoformat(timespec="seconds")
    print(f"[LOG {timestamp}] {event!r}")