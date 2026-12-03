from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[str]:
    with data_file.open() as f:
        return [list[str](line.strip()) for line in f]

def is_tree(data,row,col):
    if row<0 or col < 0 or row >= len(data) or col >= len(data[row]): 
        return False
    return data[row][col]=="#"

def find_corners(data, row, col):
    count = 0
    start_row=row
    start_col=col
    while True:
        col += 1
        row += 1
        if len(data) <= row or len(data[row]) <= col:
            return count
        else:
            if is_tree(data, start_row, col) and is_tree(data, row, start_col) and is_tree(data, row, col):
                count+=1


def find_corners_rotated(data, row, col):
    count = 0
    start_row = row
    start_col = col
    while True:
        row += 1
        act_col=col
        if len(data) <= row:
            return count
        else:
            for c in range(act_col+1, len(data[row])):
                if is_tree(data,row,c):
                    row_diff=abs(start_row-row)
                    col_diff=abs(start_col-c)
                    if is_tree(data, start_row+col_diff, start_col-row_diff) and is_tree(data, row+col_diff, c-row_diff):
                        count += 1

      
def part1(data: list[str]) -> int:
    count = 0
    for row in range(len(data)-1):
        for col in range(len(data[row])-1):
            if is_tree(data,row,col):
                count += find_corners(data,row,col)
    return count
    

def part2(data: list[str]) -> int:
    count = 0
    for row in range(len(data)-1):
        for col in range(len(data[row])-1):
            if is_tree(data,row,col):
                count += find_corners(data,row,col)
                count += find_corners_rotated(data,row,col)
    return count
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    