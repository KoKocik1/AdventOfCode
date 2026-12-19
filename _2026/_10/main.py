from math import prod
import copy
from pathlib import Path
from helpers import Board, Player, Directions, PlayerBoard, Position

data_file = Path(__file__).parent / 'data.txt'

ROBOT = '@'
PATH = "."
SHIELD = "S"
WALL = "#"

CODE = {
    0: "R",
    1: "D",
    2: "L",
    3: "U"
}

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [list(line.strip()) for line in f]


def separate(data: list[list[str]]) -> list[Board]:
    start_pos = 0
    boards = []
    for index, d in enumerate(data):
        if len(d)==0:
            boards.append(Board(data[start_pos:index]))
            start_pos = index+1
    boards.append(Board(data[start_pos:]))
    return boards


def get_to_visit(positions: dict[Position], robot: Position, board: Board):
    to_visit = []
    player = Player(board, Directions.RIGHT)
    new_positions = player.get_near_positions(robot)
    for p in new_positions:
        if board.is_character_at_position(p, PATH):
            if p not in positions:
                to_visit.append(p)
        if board.is_character_at_position(p, SHIELD):
            return p
    return to_visit


def get_to_visit_2(robot: Position, board: Board):
    to_visit = []
    player = Player(board, Directions.RIGHT)
    new_positions = player.get_near_positions(robot)
    is_shield = 0
    for p in new_positions:
        if board.is_character_at_position(p, PATH) or board.is_character_at_position(p, ROBOT):
            to_visit.append(p)
        elif board.is_character_at_position(p, WALL):
            if board.is_character_at_position(robot, SHIELD):
                is_shield = 1
            to_visit.append(robot)
        elif board.is_character_at_position(p, SHIELD):
            to_visit.append(p)
            is_shield = 1
    return to_visit, is_shield
        
    
def find_path(board, robot):
    act_step = 0
    positions = {}
    positions[robot] = act_step
    to_visit = [robot]
    for p in to_visit:
        act_step = positions[p]
        new_to_visit = get_to_visit(positions, p, board)
        if type(new_to_visit) is list:
            for v in new_to_visit:
                positions[v] = act_step + 1  
                to_visit.append(v)
        else:
            return act_step + 1


def find_paths(board, robots):
    number_of_robots = len(robots)
    act_step = 0
    robot_positions = [ {} for _ in range(number_of_robots)]
    to_visit = []
    all_robots_finish = [0 for _ in range(number_of_robots)]
    all_robot_visited_combinations = set()
    directives = ""
    for index, r in enumerate(robots):
        robot_positions[index][r] = act_step
    to_visit.append((robots, act_step, directives))
    
    pos_all_str = "".join([f"{p.col}_{p.row}|" for p in robots])
    all_robot_visited_combinations.add(pos_all_str)

    for tv, act_s, direc in to_visit:
        new_to_visit_all = []
        act_step = act_s + 1
        directives = direc
        
        for idx in range(number_of_robots):
            p = tv[idx]
            has_shield = 0
            
            # act_step = robot_positions[idx][p] + 1
            new_to_visit, include_shield = get_to_visit_2(
                p, board)
            has_shield += include_shield
            new_to_visit_all.extend(new_to_visit)
            all_robots_finish[idx] = has_shield
        
        for direction in range(4):
            all_new_pos = []
            # sprawdzenie czy w konkretnym kiedunku ruszyl sie chodz jeden robot
            # lub czy przynajmniej jeden robot trafil na nowa pozycje
            for idx in range(number_of_robots):
                pos_to_check = direction+(4*idx)
                
                pos_all = new_to_visit_all[pos_to_check]
                all_new_pos.append(pos_all)
                
            pos_all_str = "".join([f"{p.col}_{p.row}|" for p in all_new_pos])
            if pos_all_str not in all_robot_visited_combinations:
                
                all_robot_visited_combinations.add(pos_all_str)
                to_visit.append(
                    (all_new_pos, act_step, directives+CODE[direction]))
                
                # koncowy warunek
                finish = True
                for x in all_new_pos:
                    if not board.is_character_at_position(x, SHIELD):
                        finish = False
                #if sum(val for val in all_robots_finish) == number_of_robots:
                if finish:
                    print(directives+CODE[direction])
                    return act_step
                
                
                
                    
            
            
            
            
    
    
def part1(boards: list[Board]) -> int:
    
    all_paths_scores = 1
    for board in boards:
        robots = board.find_all_character_positions(ROBOT)
        shortest_paths = sum(find_path(board, robot) for robot in robots)
        all_paths_scores *= shortest_paths
    return all_paths_scores
    

def part2(boards: list[Board]) -> int:
    all_paths_scores = 1
    for board in boards:
        robots = board.find_all_character_positions(ROBOT)
        shortest_paths = find_paths(board, robots)
        all_paths_scores *= shortest_paths
    return all_paths_scores
                 
if __name__ == "__main__":
    data = read_file()
    boards = separate(data)
    print(part1(boards))
    print(part2(boards))
    