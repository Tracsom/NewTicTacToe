from typing import Tuple, List, Optional
from NewTicTacToe.models import Game, Player
from NewTicTacToe.orchestration import Orchestrator, Event
from NewTicTacToe.utils import logger, persistence
from .handlers import game_handler

def init_app(
    players: Optional[List[Player]] = None,
    ui_subscribers: Optional[List[Tuple[str, callable]]] = None
) -> Tuple[Game, Orchestrator]:
    """
    Initialize the application runtime:

    Responsibilities:
    - Create players and game
    - Create orchestrator
    - Register subscribers (game logic, logging, persistence)
    - Optionally register UI subscribers
    - Publish initial state

    Returns:
        orchestrator
    """
    # Create default players if none provided
    if players is None:
        players = [Player("X", "p1"), Player("O", "p2")]

    game = Game(players)
    orchestrator = Orchestrator()

    # Wrap game_handler to ensure errors become failed events
    def safe_game_handler(event: Event):
        try:
            game_handler(event, game, orchestrator)
        except Exception as e:
            orchestrator.publish(Event.from_error(
                error=e,
                event_type=event.type,
                payload=event.payload,
                subscriber="safe_game_handler"
            ))

    for etype in ("place_piece", "move_piece", "reset_game"):
        orchestrator.subscribe(etype, safe_game_handler)

    # Subscribe utilities
    orchestrator.subscribe("state_update", logger)
    orchestrator.subscribe("state_update", persistence)

    # Optional UI subscribers
    if ui_subscribers:
        for etype, cb in ui_subscribers:
            orchestrator.subscribe(etype, cb)

    # Publish initial state
    orchestrator.publish(Event("state_update", game.state))

    return orchestrator