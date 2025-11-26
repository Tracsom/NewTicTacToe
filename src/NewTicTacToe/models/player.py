from typing import Optional

class Player:
    """
    Represents a player in a Tic-Tac-Toe variant game.

    A player has:
    - A symbol ('X' or 'O')
    - An optional name
    - A maximum number of pieces they may place
    - A counter tracking how many pieces they have placed
    """
    
    def __init__(self, symbol: str, name: Optional[str] = None, max_pieces: int = 3) -> None:
        if max_pieces <= 0:
            raise ValueError("max_pieces must be a positive integer")

        self.symbol = symbol
        self.name = name if name is not None else ""
        self.max_pieces = max_pieces
        self.pieces_placed = 0

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("name must be of type str")
        self._name = value.strip().title() if value.strip() else ""

    @property
    def symbol(self) -> str:
        return self._symbol

    @symbol.setter
    def symbol(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("symbol must be of type str")
        val = value.upper()
        if val not in ["X", "O"]:
            raise ValueError("symbol must be 'X' or 'O'")
        self._symbol = val

    def can_place_piece(self) -> bool:
        """Return true if player may place another piece."""
        return self.pieces_placed < self.max_pieces
    
    def piece_placed(self) -> None:
        """Increment the number of pieces placed by the player."""
        if not self.can_place_piece():
            raise ValueError("Cannot place another piece")
        self.pieces_placed += 1

    def piece_removed(self) -> None:
        """Decrement the number of pieces placed by the player."""
        if self.pieces_placed <= 0:
            raise ValueError("No pieces to remove")
        self.pieces_placed -= 1

    def reset(self) -> None:
        """Resets placed pieces count."""
        self.pieces_placed = 0

    def to_dict(self) -> dict:
        """Return a serializable representation of the player."""
        return {
            "name": self.name,
            "symbol": self.symbol,
            "pieces_placed": self.pieces_placed,
            "max_pieces": self.max_pieces
        }

    def __str__(self) -> str:
        return f"{self.symbol}"
    
    def __repr__(self) -> str:
        return (
            f"Player(name={self.name!r}, symbol={self.symbol!r}, " 
            f"pieces={self.pieces_placed}/{self.max_pieces})"
        )
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Player):
            return NotImplemented
        return self.symbol == other.symbol and self.name == other.name
    
    def __hash__(self) -> int:
        return hash((self.symbol, self.name))