from pathlib import Path
from _2026._7.classes import *

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    positions = {}
    with data_file.open() as f:
        for line in f:
            line = line.strip().split(" ")
            point = line[0]
            if 'at' in line:
                pos_x, pos_y = line[3].split(",")
                pos_x = int(pos_x)
                pos_y = int(pos_y)
                type = "at"
                positions[point] = {"x": pos_x, "y": pos_y, "type": type}
            elif 'between' in line:
                point_a = line[3]
                point_b = line[5]
                type = "between"
                positions[point] = {"a": point_a, "b": point_b, "type": type}
            else:
                type = "diff"
                pos_x, pos_y = line[2].replace("+","").split(",")
                point_d = line[4]
                positions[point] = {"x": pos_x,
                                    "y": pos_y, "pos": point_d, "type": type}
    return positions
  
def prepare_to_solve(data, target):
    last_point = data[target]
    queue = [Queue(target, last_point)]
    
    for q in queue:
        q = q.data
        if q['type'] == "diff":
            queue.append(Queue(q['pos'], data[q['pos']]))
        elif q['type'] == "between":
            queue.append(Queue(q['a'], data[q['a']]))
            queue.append(Queue(q['b'], data[q['b']]))
        else:
            continue
    stack = Stack(queue)
    return stack
            

def calculate(prepared: Stack):
    positions = {}
    while prepared.size()>0:
        p = prepared.pop()
        if p.data['type'] == 'at':
            positions[p.point] = Point(int(p.data['x']), int(p.data['y']))
        elif p.data['type'] == 'between':
            a = p.data['a']
            b = p.data['b']
            point_a = positions[a]
            point_b = positions[b]
            positions[p.point] = Point(
                (point_a.x + point_b.x)/2, (point_a.y + point_b.y)/2,)
        else:
            point = positions[p.data['pos']]
            diff_x = int(p.data['x'])
            diff_y = int(p.data['y'])
            positions[p.point] = Point(
                point.x + diff_x, point.y + diff_y)
    return positions
      
def part1(data: list[list[str]]) -> int:
    prepared = prepare_to_solve(data, 'SHOVEL')
    calculated = calculate(prepared)
    return calculated['SHOVEL']
    

def part2(data: list[list[str]]) -> int:
    prepared = prepare_to_solve(data, 'WJB')
    calculated = calculate(prepared)
    return calculated['WJB']
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    