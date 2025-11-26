from typing import List, Tuple, Optional, Dict
from .board import Board
from .player import Player

Coord = Tuple[int, int]
Move = Tuple[Coord, Coord]

class GameState(Dict[str, Optional[str]]):
    board: List[List[Optional[str]]]
    current_player: str
    winner: Optional[str]

class Game:
    """
    Game class defining a Tic-Tac-Toe variant where the player can place
    up to 3 pieces, then must move existing pieces.
    """

    def __init__(self, players: List[Player]):
        """
        Initialize a new game with 2 players.

        Args:
            players: A list of exactly two player objects.
        """
        if len(players) != 2:
            raise ValueError("Game requires exactly 2 players.")
        self.board = Board()
        self._players = players
        self.player_index = 0
        self.winner: Optional[Player] = None

    @property
    def players(self) -> List[Player]:
        return self._players
    
    @players.setter
    def players(self, values: List[Player]):
        if len(values) != 2:
            raise ValueError("There must be 2 players.")
        if not all(isinstance(val, Player) for val in values):
            raise TypeError("All Players must be of type Player")
        self._players = values

    @property
    def current_player(self) -> Player:
        """Returns the Player whose turn it is."""
        return self.players[self.player_index]
    
    @property
    def state(self) -> Dict[str, Optional[str]]:
        """Return a snapshot of the game state."""
        return {
            "board": self.board.state,
            "current_player": self.current_player.symbol,
            "winner": self.winner.symbol if self.winner else None,
            "available_actions": self.available_actions()
        }
    
    def available_actions(self) -> Dict[str, object]:
        """
        Return the set of legal actions available to the current player.

        Structure:
            {
                "can_place": bool,
                "placements": List[Coord],
                "can_move": bool,
                "moves": List[Move]
            }
        """
        if self.is_over():
            return {
                "can_place": False,
                "placements": [],
                "can_move": False,
                "moves": []
            }
        
        symbol = self.current_player.symbol
        board_state = self.board.state

        can_place = self.current_player.can_place_piece()
        placements: List[Coord] = []

        if can_place:
            for r, row in enumerate(board_state):
                for c, cell in enumerate(row):
                    if cell is None:
                        placements.append((r,c))

        can_move = not can_place
        moves: List[Move] = []

        if can_move:
            own_pieces = [
                (r, c)
                for r, row in enumerate(board_state)
                for c, cell in enumerate(row)
                if cell == symbol
            ]

            empty_cells = [
                (r, c)
                for r, row in enumerate(board_state)
                for c, cell in enumerate(row)
                if cell is None
            ]

            for fr in own_pieces:
                for to in empty_cells:
                    if fr != to:
                        moves.append((fr, to))

        return {
            "can_place": can_place,
            "placements": placements,
            "can_move": can_move,
            "moves": moves
        }
    
    def next_turn(self) -> None:
        """Advance to the next player's turn."""
        self.player_index = (self.player_index + 1) % len(self.players)

    def place_piece(self, coord: Coord) -> None:
        """
        Place a piece for the current player at the given coordinate.

        Args:
            coord: (row, col) position on the board.

        Raises:
            ValueError: If the player cannot place a new piece.
        """
        if not self.current_player.can_place_piece():
            raise ValueError(f"Player {self.current_player.symbol} has already placed all pieces")
        self.board.set_symbol(self.current_player.symbol, coord)
        self.current_player.piece_placed()
        if not self.check_winner():
            self.next_turn()

    def move_piece(self, from_coord: Coord, to_coord: Coord) -> None:
        """
        Move a piece belonging to the current player

        Args:
            from_coord: (row, col) source position
            to_coord: (row, col) destination position
        """
        self.board.move_piece(self.current_player.symbol, from_coord, to_coord)
        if not self.check_winner():
            self.next_turn()

    def check_winner(self) -> Optional[Player]:
        """
        Check if there is a winner.

        Returns:
            The winning Player if one exists, else None.
        """
        if self.winner:
            return self.winner
        symbol = self.board.check_winner()
        if symbol:
            self.winner = next((p for p in self.players if p.symbol == symbol), None)
        return self.winner
    
    def is_over(self) -> bool:
        """Return True if the game has a winner."""
        return self.winner is not None
    
    def reset(self) -> None:
        """Reset the game state, clearing the board and players' pieces."""
        self.board.reset()
        for p in self.players:
            p.reset()
        self.winner = None
        self.player_index = 0

    def to_dict(self) -> dict:
        return {
            "players": [repr(p) for p in self.players],
            "state": self.state
        }

    def __str__(self) -> str:
        """Return human-readable representation of the game state."""
        return (
            f"Game<current_player={self.current_player}, winner={self.winner or 'None'}, "
            f"board=\n{self.board}>"
        )