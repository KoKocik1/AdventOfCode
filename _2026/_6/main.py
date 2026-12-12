from pathlib import Path
from _2026._6.classes import Node

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> dict:
    connections = {}
    with data_file.open() as f:
        for line in f:
            line = line.strip()
            point, conn = line.split('-')
            conn = conn.split(',')
            if point in connections:
                connections[point].updateNode(conn)
            else:
                connections[point] = Node(conn)
            for c in conn:
                if c in connections:
                    connections[c].updateNode(point)
                else:
                    connections[c] = Node(point)
    connections = {k: v for k, v in sorted(
        connections.items(), key=lambda item: item[0])}
    return connections


def check_neighborhood(act_level, data, node) -> bool:
    for n in node.connections:
        if n in data:
            child = data[n]
            if child.deep_lvl == act_level-1:
                return True
    return False
      
def add_to_dict(positions: dict[int,list], key, value):
    if key in positions:
        v = positions[key]
        positions[key] = v.append(value)  
    else:
        positions[key] = [value]
    
def calculate_deepness(data):
    level=1
    change = False
    latest_node = None
    how_many=0
    corners = []
    positions = {}
    while True:
        change = False
        for d in data:
            node = data[d]
            node.value = d
            
            if node.deep_lvl:
                continue
            
            if level == 1:
                if node.getLenght() <= 2:
                    node.deep_lvl = level
                    change = True
                    how_many += 1
                    corners.append(node)
                    positions.setdefault(level, {})[d] = node
                elif node.getLenght() <= 3:
                    node.deep_lvl = level
                    change=True
                    how_many+=1
                    
                    #add_to_dict(positions,level,node)
                    #positions.setdefault(level, []).append(node)
                    positions.setdefault(level, {})[d]=node
            else:
                if check_neighborhood(level, data, node):
                    node.deep_lvl = level
                    latest_node = d
                    change = True
                    #add_to_dict(positions, level, node)
                    #positions.setdefault(level, []).append(node)
                    positions.setdefault(level, {})[d] = node
                    
        level +=1
        
        if not change:
            return latest_node, positions, corners
    
        
def part1(data: dict) -> int:
    return calculate_deepness(data)
    
    
def find_next(act, last, positions):
    connections = act.connections
    to_choose = None
    for c in connections:
        if c in positions:
            if last is None or positions[c] != last:
                if not to_choose:
                    to_choose = c 
            
    return positions[to_choose]
    
def rot(arr):
    return list(zip(*arr[::-1]))


def imageSwap(mat, n):
    for i in range(n):
        for j in range(i + 1):
            t = mat[i][j]
            mat[i][j] = mat[j][i]
            mat[j][i] = t
            
def rotate(arr, expected, final_pos):
    while True:
        checked = True
        counter = 4
        x_diff = None
        y_diff = None
        
        for row in range(len(arr)):
            if not checked:
                break
            for col in range(len(arr[row])):
                if arr[row][col].value in expected:
                    exp = expected[arr[row][col].value]
                    new_x_diff = exp[0] - col
                    new_y_diff = exp[1] - row
                    if x_diff:
                        if new_x_diff != x_diff and new_y_diff != y_diff:
                            checked = False
                            break
                    else:
                        x_diff = new_x_diff
                        y_diff = new_y_diff
                        
                        
        if checked:
            for a in range(len(arr)):
                for b in range(len(arr[a])):
                    if arr[a][b].value == final_pos:
                        return f"{b+x_diff},{a+y_diff}"
        else:
            arr = rot(arr)
            counter -= 1
            if counter == 0:
                counter = 4
                arr = imageSwap(arr, len(arr))
                
            
            

        
FINDINGS = [ '1','2','3','7' ]


def part2(middle, positions, corners) -> int:
    width = (len(positions))*2 -1
    arr = [[None] * (width) for _ in range(width)]
    level = 1
    act = corners[0]
    last = None
    col = 0
    coordinates = []
    
    for row in range(width):
        arr[col][row] = act
        new_pos = find_next(act, last, positions[level])
        last = act
        act = new_pos
        
    for col in range(width):
        for row in range(width):
            act = arr[col][row]
            left = arr[col][row - 1] if row > 0 else None
            up = arr[col-1][row] if col > 0 else None
            right = arr[col][row + 1] if row < (width-1) else None
            
            if act.value in FINDINGS:
                coordinates.append(act)
                
            if col == width - 1:
                continue   
                
            connections = act.connections #copy for future
            if left and left.value in connections:
                connections.remove(left.value)
            
            if up and up.value in connections:
                connections.remove(up.value)
                
            if right and right.value in connections:
                connections.remove(right.value)
            
            point = None
            conn = connections.pop()
            for p in positions:
                if conn in positions[p]:
                    point = positions[p][conn]
                    break
            # if level in positions and conn in positions[level]:
            #     point = positions[level][conn]
            # elif level + 1 in positions and conn in positions[level + 1]:
            #     point = positions[level + 1][conn]
            # elif level - 1 in positions and conn in positions[level - 1]:
            #     point = positions[level - 1][conn]
            arr[col+1][row] = point
        level += 1
    
    return rotate(
        arr,
        # {'1': [11, 20], '2': [10, 22], '3': [12, 20]}, # 7
        # '7')
        {'1': [47, 30], '2': [29, 59], '3': [56, 35]}, # 2026
        '2026')
        
    
    # for row in range(len(rotated)):
    #     for col in range(len(row)):
    #         if rotated[row][col].value == "7":
    #             return f"{row},{col}"
             
if __name__ == "__main__":
    data = read_file()
    middle, positions, corners = part1(data)
    print(middle)
    print(part2(middle, positions, corners))
    