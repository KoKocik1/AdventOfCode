from enum import Enum


class Position:
    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

    @staticmethod
    def create_from_position(position: 'Position') -> 'Position':
        return Position(position.row, position.col)

    def move(self, direction: str) -> 'Position':
        if direction == 'up':
            return Position(self.row - 1, self.col)
        elif direction == 'down':
            return Position(self.row + 1, self.col)
        elif direction == 'left':
            return Position(self.row, self.col - 1)
        elif direction == 'right':
            return Position(self.row, self.col + 1)
        else:
            return None

    def __eq__(self, other: object) -> bool:
        """Compare two Position objects by their row and col values."""
        if not isinstance(other, Position):
            return False
        return self.row == other.row and self.col == other.col
    
    def __ne__(self, other: object) -> bool:
        return not self.__eq__(other)
    
    def __hash__(self) -> int:
        """Make Position hashable so it can be used in sets and as dictionary keys."""
        return hash((self.row, self.col))
    
    def __str__(self):
        return f"Position(row={self.row}, col={self.col})"

class BoardArray:
    def __init__(self, width: int, height: int, default='.'):
        # For extremely large boards, only store explicitly set values in a dict;
        # treat anything not set as the default.
        self.width = width
        self.height = height
        self.default = default
        self.cells = {}  # dict[(row, col)] = value

    def set(self, position: Position, value: str):
        self.cells[position] = value

    def get(self, position: Position) -> str:
        return self.cells.get(position, self.default)
    
    def is_character_at_position(self, position: Position, character: str) -> bool:
        return self.get(position) == character
    
    def __str__(self):
        #print . if its not in set, else print the value
        for row in range(self.height):
            for col in range(self.width):
                if Position(row, col) in self.cells:
                    print(self.cells[Position(row, col)], end='')
                else:
                    print('.', end='')
            print()
        return ''
    
    def __repr__(self):
        return self.__str__()
    
class Board:
    def __init__(self, board: list[list[str]]):
        self.board = board

    def get_row_length(self) -> int:
        return len(self.board[0])

    def get_column_length(self) -> int:
        return len(self.board)

    def get_character(self, position: Position) -> str:
        if self.is_out_of_board(position):
            return None
        return self.board[position.row][position.col]

    def is_character_at_position(self, position: Position | None, character: str) -> bool:
        if position is None:
            return False
        return self.get_character(position) == character

    def find_character_position(self, character: str) -> Position | None:
        for row in range(self.get_column_length()):
            for col in range(self.get_row_length()):
                if self.is_character_at_position(Position(row, col), character):
                    return Position(row, col)
        return None

    def find_all_character_positions(self, character: str) -> list[Position]:
        positions = []
        for row in range(self.get_column_length()):
            for col in range(self.get_row_length()):
                if self.is_character_at_position(Position(row, col), character):
                    positions.append(Position(row, col))
        return positions

    def find_first_character_position(self, character: str) -> Position | None:
        for row in range(self.get_column_length()):
            for col in range(self.get_row_length()):
                if self.is_character_at_position(Position(row, col), character):
                    return Position(row, col)
        return None

    def get_all_characters(self) -> list[str]:
        """Return a list of all unique characters on the board."""
        characters: set[str] = set()
        for row in range(self.get_column_length()):
            for col in range(self.get_row_length()):
                characters.add(self.get_character(Position(row, col)))
        return list(characters)

    def set_character_at_position(self, position: Position, character: str):
        self.board[position.row][position.col] = character

    def is_out_of_board(self, position: Position) -> bool:
        """Check if a position is outside the board boundaries."""
        if not position:
            return True
        return (position.row < 0 or position.row >= self.get_column_length() or
                position.col < 0 or position.col >= self.get_row_length())

    def count_characters(self, character: str) -> int:
        count = 0
        for row in range(self.get_column_length()):
            for col in range(self.get_row_length()):
                if self.is_character_at_position(Position(row, col), character):
                    count += 1
        return count

    def __str__(self):
        return '\n'.join([''.join(row) for row in self.board])

    def __repr__(self):
        return self.__str__()


class Directions(Enum):
    UP = 'up'
    RIGHT = 'right'
    DOWN = 'down'
    LEFT = 'left'


class Player:
    def __init__(self, board: Board, direction: Directions = Directions.UP):
        self.board = board
        self.directions = [Directions.UP, Directions.RIGHT,
                           Directions.DOWN, Directions.LEFT]
        self.direction = direction

    def turn_right(self) -> None:
        self.direction = self.directions[(self.directions.index(self.direction) + 1) % 4]
        
    def turn_left(self) -> None:
        self.direction = self.directions[(self.directions.index(self.direction) - 1) % 4]
    
    def get_direction(self) -> Directions:
        return self.direction
    
    def set_direction(self, direction: Directions) -> None:
        self.direction = direction
    
    def get_in_front_of(self, position: Position) -> str:
        direction_name = self.direction
        position = None
        if direction_name == Directions.UP:
            position = Position(position.row - 1, position.col)
        elif direction_name == Directions.RIGHT:
            position = Position(position.row, position.col + 1)
        elif direction_name == Directions.DOWN:
            position = Position(position.row + 1, position.col)
        elif direction_name == Directions.LEFT:
            position = Position(position.row, position.col - 1)
        if position is None:
            return None
        return self.board.get_character(position)
        
    def move(self, current_position: Position) -> Position | None:
        """Move one step in the current direction from the given position."""
        direction_name = self.direction

        if direction_name == Directions.UP:
            new_position = Position(
                current_position.row - 1, current_position.col)
        elif direction_name == Directions.RIGHT:
            new_position = Position(
                current_position.row, current_position.col + 1)
        elif direction_name == Directions.DOWN:
            new_position = Position(
                current_position.row + 1, current_position.col)
        elif direction_name == Directions.LEFT:
            new_position = Position(
                current_position.row, current_position.col - 1)
        else:
            return None

        if self.board.is_out_of_board(new_position):
            return None
        return new_position
    
    def get_near_positions(self, current_position: Position) -> Position | None:
        """Move one step in the current direction from the given position."""
        positions = []
        for x in range(4):
            pos = self.move(current_position)
            if pos:
                positions.append(pos)
            self.turn_right()
        return positions

    def is_valid_position(self, position: Position, character: str) -> bool:
        """Check if position does NOT contain the specified character."""
        return not self.board.is_character_at_position(position, character)
    
class PlayerBoard:
    def __init__(self, board: Board, player: Player):
        self.board = board
        self.player = player
        self.positions = {}
    
    def find_near_characters(self, point: Position):
        self.positions[Directions.UP] = self.board.get_character(self.player.move(point))
        self.player.turn_right()
        self.positions[Directions.RIGHT] = self.board.get_character(self.player.move(point))
        self.player.turn_right()
        self.positions[Directions.DOWN]=self.board.get_character(self.player.move(point))
        self.player.turn_right()
        self.positions[Directions.LEFT]=self.board.get_character(self.player.move(point))
        self.player.turn_right()
