from typing import List, Tuple, Optional, Dict, Any
from copy import deepcopy

class Board:
    """Represents a Tic-Tac-Toe board."""

    SIZE: int = 3

    def __init__(self):
        """Initialize the empty 3x3 board."""
        self._cells: List[List[Optional[str]]] = [
            [None for _ in range(self.SIZE)] for _ in range(self.SIZE)
        ]

    @property
    def state(self) -> List[List[Optional[str]]]:
        """Return state of the board."""
        return deepcopy(self._cells)
    
    def _valid_coord(self, coord: Tuple[int, int]) -> bool:
        """Return True if (row, col) is within board bounds."""
        row, col = coord
        return 0 <= row < self.SIZE and 0 <= col < self.SIZE

    def get_cell(self, coord: Tuple[int, int]) -> Optional[str]:
        """Return the symbol at the given coordinate, or None if empty."""
        if not self._valid_coord(coord):
            raise ValueError(f"invalid coordinate {coord}")
        row, col = coord
        return self._cells[row][col]

    def set_symbol(self, symbol: Optional[str], coord: Tuple[int, int]) -> None:
        """
        Place a symbol at the given coordinate.

        Args:
            symbol: Player symbol or None to clear.
            coord: (row, col) coordinate.
        """
        if not self._valid_coord(coord):
            raise ValueError(f"invalid coordinate {coord}")
        if symbol is not None and self.get_cell(coord) is not None:
            raise ValueError(f"{coord} already has a piece {self.get_cell(coord)}")
        row, col = coord
        self._cells[row][col] = symbol

    def move_piece(self, symbol: str, from_coord: Tuple[int, int], to_coord: Tuple[int, int]) -> None:
        """
        Move a piece belonging to `symbol` from one cell to another.
        """
        if not (self._valid_coord(from_coord) and self._valid_coord(to_coord)):
            raise ValueError(f"Invalid coordinate: from {from_coord}, to: {to_coord}")
        
        if self.get_cell(from_coord) != symbol:
            raise ValueError(f"Source {from_coord} does not contain {symbol}")
        
        if self.get_cell(to_coord) is not None:
            raise ValueError(f"Destination {to_coord} is occupied")
        
        self.set_symbol(symbol, to_coord)
        self.set_symbol(None, from_coord)

    def check_winner(self) -> Optional[str]:
        """Return the winning symbol if there is one, else None."""
        lines: List[List[Optional[str]]] = []

        # Rows
        lines.extend(self._cells)

        # Columns
        columns = [[self._cells[r][c] for r in range(self.SIZE)] for c in range(self.SIZE)]
        lines.extend(columns)

        # Diagonals
        lines.append([self._cells[i][i] for i in range(self.SIZE)])
        lines.append([self._cells[i][self.SIZE - 1 - i] for i in range(self.SIZE)])

        for line in lines:
            if line[0] and all(cell == line[0] for cell in line):
                return line[0]
        return None
    
    def reset(self):
        """Clears the board, resetting all cells to None."""
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                self._cells[r][c] = None

    def to_dict(self) -> Dict[str, Any]:
        return {"cells": deepcopy(self._cells)}

    def __str__(self) -> str:
        """Return a human-readable string representation of the board."""
        return "\n".join("|".join(cell or "-" for cell in row) for row in self._cells)