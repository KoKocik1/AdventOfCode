from pathlib import Path
from collections import Counter

CODE = list("roygbv")
FARTHEST_CODE = [CODE[-i] for i in range(len(CODE))]
data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[str]:
    with data_file.open() as f:
        line = f.readline().strip()
        return list(line)

def calculate_distance(act_color: str, color: str) -> int:
    act_position = CODE.index(act_color)
    next_position = CODE.index(color)
    
    move = next_position - act_position
    if move < 1:
        move += len(CODE)
    return move


def sort_program(program: list[str]) -> list[str]:
    counted_program = Counter(program)
    new_program = []
    for p in FARTHEST_CODE:
        new_program.extend(p * counted_program[p])
    return new_program
    

def part1(program: list[str]) -> int:
    count = 0
    act_pos = "r"
    for p in program:
        count += calculate_distance(act_pos, p)
        act_pos = p
    return count
    

def part2(program: list[str]) -> int:
    sorted_program = sort_program(program)
    return part1(sorted_program)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    