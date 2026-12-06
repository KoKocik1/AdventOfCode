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
        
    
def calculate_deepness(data):
    level=1
    change = False
    latest_node = None
    how_many=0
    while True:
        change = False
        for d in data:
            node = data[d]
            
            if node.deep_lvl:
                continue
            
            if level == 1:
                if node.getLenght() <= 3:
                    node.deep_lvl = level
                    change=True
                    how_many+=1
            else:
                if check_neighborhood(level, data, node):
                    node.deep_lvl = level
                    latest_node = d
                    change = True
        
        if level == 1:
            a=100
            
        level +=1
        
        if not change:
            return latest_node
    
        
def part1(data: dict) -> int:
    return calculate_deepness(data)
    
    

def part2(data: list[list[str]]) -> int:
    return 0
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    