from NewTicTacToe.orchestration import Event, Orchestrator
from NewTicTacToe.models import Game

def game_handler(event: Event, game: Game, orchestrator: Orchestrator) -> None:
    """
    Core game event handler.

    Responsibilities:
    - Interpret game-related events
    - Apply the corresponding Game model operation
    - Publish a standardized 'failed' event on error
    - Always publish a 'state_update' event afterward
    """

    try:
        if event.type == "place_piece":
            game.place_piece(event.payload["coord"])

        elif event.type == "move_piece":
            game.move_piece(event.payload["from"], event.payload["to"])

        elif event.type == "reset_game":
            game.reset()

        else:
            raise ValueError(f"Unknown event type: {event.type}")

    except Exception as e:
        orchestrator.publish(Event.from_error(
            error=e,
            event_type=event.type,
            payload=event.payload,
            subscriber="game_handler"
        ))

    orchestrator.publish(Event("state_update", game.state))