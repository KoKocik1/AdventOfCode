from math import prod
import copy
from pathlib import Path
from helpers import Board, Player, Directions, PlayerBoard, Position
import heapq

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


def get_to_visit_all(positions: dict[Position], robot: Position, board: Board):
    to_visit = []
    player = Player(board, Directions.RIGHT)
    new_positions = player.get_near_positions(robot)
    for p in new_positions:
        if board.is_character_at_position(p, PATH) or board.is_character_at_position(p, SHIELD) or board.is_character_at_position(p, ROBOT):
            if p not in positions:
                to_visit.append(p)
    return to_visit

def get_to_visit(positions: dict[Position], robot: Position, board: Board):
    to_visit = []
    player = Player(board, Directions.RIGHT)
    new_positions = player.get_near_positions(robot)
    for p in new_positions:
        if board.is_character_at_position(p, PATH) or board.is_character_at_position(p, ROBOT):
            if p not in positions:
                to_visit.append(p)
        if board.is_character_at_position(p, SHIELD):
            return p
    return to_visit


def get_to_visit_2(robot: Position, board: Board):
    to_visit = []
    player = Player(board, Directions.RIGHT)
    new_positions = player.get_near_positions(robot)
    for p in new_positions:
        if board.is_character_at_position(p, PATH) or board.is_character_at_position(p, ROBOT):
            to_visit.append(p)
        elif board.is_character_at_position(p, WALL):
            to_visit.append(robot)
        elif board.is_character_at_position(p, SHIELD):
            to_visit.append(p)
    return to_visit
        
    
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
    return 0


def mark_paths(board, robot, positions):
    act_step = 0
    positions[robot] = act_step
    to_visit = [robot]
    for p in to_visit:
        act_step = positions[p]
        new_to_visit = get_to_visit_all(positions, p, board)
        for v in new_to_visit:
            positions[v] = act_step + 1
            to_visit.append(v)
    
    return positions

def calculate_distance(robots, positions):
    distance = []
    for r in robots:
        distance.append(positions[r])          
    return max(distance)

def find_paths(board, robots, positions):
    number_of_robots = len(robots)
    act_step = 0
    to_visit = []
    counter = 0
    all_robot_visited_combinations = set()
    heapq.heappush(to_visit, (act_step +
                   calculate_distance(robots, positions), act_step, counter, robots))
    
    counter += 1
    pos_all_str = "".join([f"{p.col}_{p.row}|" for p in robots])
    all_robot_visited_combinations.add(pos_all_str)

    while to_visit:
        # tutaj posortowac wg nowego klucza ktorym jest odleglosc, aktualny step
        # przeslalem path tutaj, w momencie dodawania obliczyc odleglosc wszystkich robotow od shield
        _, act_s, _, tv = heapq.heappop(to_visit)
        new_to_visit_all = []
        act_step = act_s + 1
        
        for idx in range(number_of_robots):
            p = tv[idx]
            new_to_visit = get_to_visit_2(
                p, board)
            new_to_visit_all.extend(new_to_visit)
        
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
                heapq.heappush(to_visit, 
                               (act_step+calculate_distance(all_new_pos, positions), act_step, counter,  all_new_pos))
                counter += 1
                
                # koncowy warunek
                finish = True
                for x in all_new_pos:
                    if not board.is_character_at_position(x, SHIELD):
                        finish = False

                if finish:
                    print(f"Part: {act_step}")
                    return act_step
    
def part1(boards: list[Board]) -> int:
    all_paths_scores = 1
    for board in boards:
        robots = board.find_all_character_positions(ROBOT)
        shortest_paths = 0
        for robot in robots:
            shortest_path = find_path(board, robot)
            shortest_paths += shortest_path
        all_paths_scores *= shortest_paths
    return all_paths_scores
    

def part2(boards: list[Board]) -> int:
    all_paths_scores = 1
    for idx, board in enumerate(boards):
        robots = board.find_all_character_positions(ROBOT)
        shields = board.find_all_character_positions(SHIELD)
        positions = {}
        for s in shields:
            mark_paths(board, s, positions)
        shortest_paths = find_paths(board, robots, positions)
        all_paths_scores *= shortest_paths
    return all_paths_scores
                 
if __name__ == "__main__":
    data = read_file()
    boards = separate(data)
    print(part1(boards))
    print(part2(boards))
    