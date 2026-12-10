from pathlib import Path
from _2024._15.classes import UP
from helpers import Directions
from helpers.array_helper import Board, Player, PlayerBoard, Position
data_file = Path(__file__).parent / 'data.txt'

BROKEN_WIRE = "."
DOWN_TO_LEFT = "7"
DOWN_TO_RIGHT = "F"
UP_TO_RIGHT = "L"
UP_TO_LEFT = "J"
LEFT_RIGHT = "-"
UP_DOWN = "|"

PRICE ={
    UP_DOWN: 2,
    LEFT_RIGHT: 3,
    DOWN_TO_RIGHT: 5,
    DOWN_TO_LEFT: 7,
    UP_TO_RIGHT: 11,
    UP_TO_LEFT: 13
}

UP_WALLS = [None, "L", "J", "#", "-"]
LEFT_WALLS = [None, "7", "J", "#", "|"]
DOWN_WALLS = [None, "7", "F", "#", "-"]
RIGHT_WALLS = [None, "F", "L", "#", "|"]

UP_CONNECTIONS = ["7", "F", "|"]
DOWN_CONNECTIONS = ["L", "J", "|"]
LEFT_CONNECTIONS = ["L", "F", "-"]
RIGHT_CONNECTIONS = ["7", "J", "-"]

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [list(line.strip()) for line in f]
    
def set_corners(board: Board, playerBoard: PlayerBoard, point: Position):
    if playerBoard.positions[Directions.UP] in UP_WALLS:
        # Right UP Corner
        if playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS:
            board.set_character_at_position(point, DOWN_TO_LEFT)
            return True
        # Left UP corner
        if playerBoard.positions[Directions.LEFT] in LEFT_WALLS:
            board.set_character_at_position(point, DOWN_TO_RIGHT)
            return True
        
        # between walls (connection from one, connection from other, both .)
        if playerBoard.positions[Directions.RIGHT] in RIGHT_CONNECTIONS and playerBoard.positions[Directions.DOWN] in DOWN_WALLS:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True
        if playerBoard.positions[Directions.DOWN] in DOWN_WALLS and playerBoard.positions[Directions.RIGHT] in BROKEN_WIRE and playerBoard.positions[Directions.LEFT] in BROKEN_WIRE:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True
        if playerBoard.positions[Directions.LEFT] in LEFT_CONNECTIONS and playerBoard.positions[Directions.DOWN] in DOWN_WALLS:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True
        
    if playerBoard.positions[Directions.DOWN] in DOWN_WALLS:
        # right down corner
        if playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS:
            board.set_character_at_position(point, UP_TO_LEFT)
            return True
        # Left down corner
        if playerBoard.positions[Directions.LEFT] in LEFT_WALLS:
            board.set_character_at_position(point, UP_TO_RIGHT)
            return True

        # between walls (connection from one, connection from other, both .)
        if playerBoard.positions[Directions.RIGHT] in RIGHT_CONNECTIONS and playerBoard.positions[Directions.UP] in UP_WALLS:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True
        if playerBoard.positions[Directions.UP] in UP_WALLS and playerBoard.positions[Directions.RIGHT] in BROKEN_WIRE and playerBoard.positions[Directions.LEFT] in BROKEN_WIRE:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True
        if playerBoard.positions[Directions.LEFT] in LEFT_CONNECTIONS and playerBoard.positions[Directions.UP] in UP_WALLS:
            board.set_character_at_position(point, LEFT_RIGHT)
            return True

    if playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS:
        # between walls (connection from one, connection from other, both .)
        if playerBoard.positions[Directions.DOWN] in DOWN_CONNECTIONS and playerBoard.positions[Directions.LEFT] in LEFT_WALLS:
            board.set_character_at_position(point, UP_DOWN)
            return True
        if playerBoard.positions[Directions.UP] in UP_CONNECTIONS and playerBoard.positions[Directions.LEFT] in LEFT_WALLS:
            board.set_character_at_position(point, UP_DOWN)
            return True
        if playerBoard.positions[Directions.LEFT] in LEFT_WALLS and playerBoard.positions[Directions.UP] in BROKEN_WIRE and playerBoard.positions[Directions.DOWN] in BROKEN_WIRE:
            board.set_character_at_position(point, UP_DOWN)
            return True
        
    if playerBoard.positions[Directions.LEFT] in LEFT_WALLS:
        # between walls (connection from one, connection from other, both .)
        if playerBoard.positions[Directions.DOWN] in DOWN_CONNECTIONS and playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS:
            board.set_character_at_position(point, UP_DOWN)
            return True
        if playerBoard.positions[Directions.UP] in UP_CONNECTIONS and playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS:
            board.set_character_at_position(point, UP_DOWN)
            return True
        if playerBoard.positions[Directions.RIGHT] in RIGHT_WALLS and playerBoard.positions[Directions.UP] in BROKEN_WIRE and playerBoard.positions[Directions.DOWN] in BROKEN_WIRE:
            board.set_character_at_position(point, UP_DOWN)
            return True
    
    # STRAIGHT
    if playerBoard.positions[Directions.UP] in UP_CONNECTIONS and playerBoard.positions[Directions.DOWN] in DOWN_CONNECTIONS:
        board.set_character_at_position(point, UP_DOWN)
        return True
    if playerBoard.positions[Directions.RIGHT] in RIGHT_CONNECTIONS and playerBoard.positions[Directions.LEFT] in LEFT_CONNECTIONS:
        board.set_character_at_position(point, LEFT_RIGHT)
        return True
    
    # Corners
    if playerBoard.positions[Directions.RIGHT] in RIGHT_CONNECTIONS and playerBoard.positions[Directions.DOWN] in DOWN_CONNECTIONS:
        board.set_character_at_position(point, DOWN_TO_RIGHT)
        return True
    if playerBoard.positions[Directions.DOWN] in DOWN_CONNECTIONS and playerBoard.positions[Directions.LEFT] in LEFT_CONNECTIONS:
        board.set_character_at_position(point, DOWN_TO_LEFT)
        return True
    if playerBoard.positions[Directions.LEFT] in LEFT_CONNECTIONS and playerBoard.positions[Directions.UP] in UP_CONNECTIONS:
        board.set_character_at_position(point, UP_TO_LEFT)
        return True
    if playerBoard.positions[Directions.UP] in UP_CONNECTIONS and playerBoard.positions[Directions.RIGHT] in RIGHT_CONNECTIONS:
        board.set_character_at_position(point, UP_TO_RIGHT)
        return True

    return False
         

def calculate_score(board):
    sum=0
    for col in range(board.get_column_length()):
        for row in range(board.get_row_length()): 
            multiply = 1 + (1000 * col) + (1 * row)
            wire = board.get_character(Position(row, col))
            if wire in PRICE:
                sum += multiply * PRICE[wire]
    return sum
                
    
    
def part1(data: list[list[str]]) -> int:
    board = Board(data)
    player = Player(board)
    playerBoard = PlayerBoard(board, player)
    again = True
    while again:
        all_broken = board.find_all_character_positions(BROKEN_WIRE)
        again = False
        for broken in all_broken:
            playerBoard.find_near_characters(broken)
            changed = set_corners(board, playerBoard, broken)
            if changed:
                again = True
    print(board)
    
    return calculate_score(board)
    
def part2(data: list[list[str]]) -> int:
    return 0
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    