from pathlib import Path
from _2026._7.classes import *
import numpy as np
data_file = Path(__file__).parent / 'data.txt'

def add_to_unique(unique, id, point):
    if point not in unique:
        unique[point] = id
        id += 1
    return id

def read_file() -> list[list[str]]:
    unique_i = 0
    positions = []
    unique = {}
    with data_file.open() as f:
        for line in f:
            line = line.strip().split(" ")
            point = line[0]
            unique_i = add_to_unique(unique, unique_i, point)
            if 'at' in line:
                pos_x, pos_y = line[3].split(",")
                pos_x = int(pos_x)
                pos_y = int(pos_y)
                type = "at"
                positions.append(
                    {"key": point, "x": pos_x, "y": pos_y, "type": type})
            elif 'between' in line:
                point_a = line[3]
                point_b = line[5]
                unique_i = add_to_unique(unique, unique_i, point_a)
                unique_i = add_to_unique(unique, unique_i, point_b)
                type = "between"
                
                positions.append(
                    {"key": point, "a": point_a, "b": point_b, "type": type})
                
                # positions.add(
                #     {"middle": point, "a": point_b, "type": type+"_m"})
                
                # positions.add(
                #     {"a": point_a, "middle": point, "type": type+"_m"})
                 
            else:
                type = "diff"
                type_r = "diff_r"
                pos_x, pos_y = line[2].replace("+","").split(",")
                pos_x = int(pos_x)
                pos_y = int(pos_y)
                point_d = line[4]
                unique_i = add_to_unique(unique, unique_i, point_d)
                positions.append(
                    {"key": point, "x": pos_x, "y": pos_y, "pos": point_d, "type": type})
                
                # positions.add(
                #     {"x": -pos_x, "y": -pos_y, "pos": point, "type": type_r})
                
    return positions, unique


def create_matrix(data, unique):
    row_len = len(unique)
    matrix_x = []
    matrix_x_score = []
    matrix_y = []
    matrix_y_score = []
    for v in data:
        row_x = [0] * row_len
        row_y = [0] * row_len
        key = v['key']
        idx_key = unique[key]
        if v['type'] == "diff": # or v['type'] == "diff_r":
            # N is +3 from F      →  N - F       = 3
            point = v['pos']
            diff_x = int(v['x'])
            diff_y = int(v['y'])
            idx = unique[point]
            row_x[idx_key] = 1
            row_y[idx_key] = 1
            row_x[idx] = -1
            row_y[idx] = -1
            # row_x[row_len-1] = diff_x
            # row_y[row_len-1] = diff_y
            matrix_x_score.append(diff_x)
            matrix_y_score.append(diff_y)
            
        elif v['type'] == "at":
            # N is at 10          →  N           = 10
            row_x[idx_key] = 1
            row_y[idx_key] = 1
            # row_x[row_len-1] = int(v['x'])
            # row_y[row_len-1] = int(v['y'])
            matrix_x_score.append(int(v['x']))
            matrix_y_score.append(int(v['y']))
            
        elif v['type'] == "between":
            # N is between A and B →  2N - A - B  = 0
            row_x[idx_key] = 2
            row_y[idx_key] = 2
            a = v['a']
            b = v['b']
            idx_a = unique[a]
            idx_b = unique[b]
            row_x[idx_a] = -1
            row_y[idx_a] = -1
            row_x[idx_b] = -1
            row_y[idx_b] = -1
            matrix_x_score.append(0)
            matrix_y_score.append(0)
        matrix_x.append(row_x)
        matrix_y.append(row_y)
        # elif v['type'] == "between_m":
        #     if v['a'] in solutions and v['middle'] in solutions:
        #         other = solutions[v['a']]
        #         mid = solutions[v['middle']]
        #         if key not in solutions:
        #             run = True
        #         solutions[key] = Point(
        #             2 * mid.x - other.x,
        #             2 * mid.y - other.y,
        #         )

    return matrix_x, matrix_x_score, matrix_y, matrix_y_score


def solve_matrix(matrix, solutions):
    return np.linalg.lstsq(matrix, solutions)


def handle_matrix(data: list[list[str]], unique: set[str]):
    matrix_x, matrix_x_score, matrix_y, matrix_y_score = create_matrix(
        data, unique)
    solved_x = solve_matrix(matrix_x, matrix_x_score)
    solved_y = solve_matrix(matrix_y, matrix_y_score)
    return solved_x, solved_y


def get_solution(solved_x, solved_y, point):
    # x = str(int(solved_x[0][unique[point]]))
    # y = str(int(solved_y[0][unique[point]]))
    x = str(round(solved_x[0][unique[point]]))
    y = str(round(solved_y[0][unique[point]]))
    return f"{x},{y}"

def part1(solved_x, solved_y) -> int:
    return get_solution(solved_x, solved_y, 'SHOVEL')
    

def part2(solved_x, solved_y) -> int:
    return get_solution(solved_x, solved_y, 'X')
                 
if __name__ == "__main__":
    data, unique = read_file()
    solution_x, solution_y = handle_matrix(data, unique)
    print(part1(solution_x, solution_y))
    print(part2(solution_x, solution_y))
    