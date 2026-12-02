from pathlib import Path

from helpers import GetFile, time_and_print
from _2025._12.classes import Shape

def part1(array: list[list[int]]) -> int:
    return 0


def part2(array: list[list[int]]) -> int:
    return 0

def get_data(file: GetFile) -> list[Shape]:
    shapes = []
    for line in file:
        if line.startswith('0:'):
            shapes.append(Shape(line.split(':')[1].strip()))
    return shapes

def main():
    data_file = Path(__file__).parent / 'data/test.txt'
    file = GetFile(str(data_file), delimiter='\n')
    array = file.get_2d_array()
    
    result1 = time_and_print("Part 1", part1, array)
    result2 = time_and_print("Part 2", part2, array)


if __name__ == "__main__":
    main()
