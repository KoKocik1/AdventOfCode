from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [list(line.strip()) for line in f]

def is_tree(data,row,col):
    if row < 0 or col < 0 or row >= len(data) or col >= len(data[row]): 
        return False
    return data[row][col] == "#"

def find_corners(data, row, col):
    count = 0
    max_size = min(len(data) - row, len(data[row]) - col)
    for s in range(1, max_size):
        if is_tree(data, row, col + s) and is_tree(data, row + s, col) and is_tree(data, row + s, col + s):
            count += 1
    return count


def find_corners_rotated(data, start_row, start_col):
    count = 0
    for row in range(start_row + 1, len(data)):
        for col in range(start_col + 1, len(data[row])):
            if not is_tree(data, row, col):
                continue

            row_diff = row - start_row
            col_diff = col - start_col
            if is_tree(data, start_row + col_diff, start_col - row_diff) and is_tree(data, row + col_diff, col - row_diff):
                count += 1
    return count

      
def part1(data: list[list[str]]) -> int:
    count = 0
    for row in range(len(data) - 1):
        for col in range(len(data[row]) - 1):
            if is_tree(data, row, col):
                count += find_corners(data, row, col)
    return count
    

def part2(data: list[list[str]]) -> int:
    count = 0
    for row in range(len(data) - 1):
        for col in range(len(data[row]) - 1):
            if is_tree(data, row, col):
                count += find_corners(data, row, col)
                count += find_corners_rotated(data, row, col)
    return count
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    