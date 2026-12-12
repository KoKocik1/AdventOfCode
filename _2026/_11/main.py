from pathlib import Path
from tqdm import tqdm

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [list(line.strip().split(" ")) for line in f]
      
def part1(data: list[list[str]], acc=2026) -> int:
    for d in data:
        a = d[2]
        operation = d[3]
        b = d[4]
        value = None
        
        if a == "acc":
            a = acc
        else:
            a = int(a)
            
        if b == "acc":
            b = acc
        else:
            b = int(b)
        
        
        if len(d)>5:
            greater_less = d[7]
            value = int(d[8])
        
        if value:
            if greater_less == ">":
                if acc<=value:
                    continue
            else:
                if acc>=value:
                    continue
                
        if operation == "+":
            acc = a + b
        else:
            acc = a - b
    return acc
                 

def check_condition(greater_less, value, s):
    if greater_less == "<":
        if s < value:
            return True
    else:
        if s > value:
            return True
    return False
    

def part2(data: list[list[str]]) -> int:
    
    solutions = [2026]
    for d in tqdm(data):
        a = d[2]
        operation = d[3]
        b = d[4]
        value = None
        where_is_acc = None
        
        if a == "acc":
            where_is_acc = "a"
        else:
            a = int(a)

        if b == "acc":
            where_is_acc = "b"
        else:
            b = int(b)
        
        if len(d) > 5:
            greater_less = d[7]
            value = int(d[8])
            
        new_solutions = set()     
        for s in solutions:

            if value:
                if greater_less == "<":
                    if s >= value:
                        new_solutions.add(s)
                else:
                    if s <= value:
                        new_solutions.add(s)

                if operation == "+":
                    if where_is_acc == "a":
                        v = (s - b)
                        if check_condition(greater_less, value, v):
                            new_solutions.add(v)
                    else:
                        v = s - a
                        if check_condition(greater_less, value, v):
                            new_solutions.add(v)
                else:
                    if where_is_acc == "a":
                        v = (s + b)
                        if check_condition(greater_less, value, v):
                            new_solutions.add(v)
                    else:
                        v = (a - s)
                        if check_condition(greater_less, value, v):
                            new_solutions.add(v)
            else:
                if operation == "+":
                    if where_is_acc == "a":
                        new_solutions.add(s - b)
                    else:
                        new_solutions.add(s - a)
                else:
                    if where_is_acc == "a":
                        new_solutions.add(s + b)
                    else:
                        new_solutions.add(a - s)
        print(new_solutions)
        solutions = new_solutions
    
    # final_solution = set()
    # data = data[::-1]
    # for s in tqdm(new_solutions):
    #     value = part1(data, s)
    #     if value == 2026:
    #         final_solution.add(s)
    return len(new_solutions)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data,2026))
    print(part2(data[::-1]))
    