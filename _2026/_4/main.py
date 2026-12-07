from pathlib import Path
import math
import re
from itertools import product



data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [line.strip() for line in f]

def prepare_combinations(code, options):
    r = code.count('?')
    if r ==0:
        return [code]
    
    to_replace = list(product(options, repeat=r))
    combinations = []
    for rep in to_replace:
        pos=0
        new_comb = ''
        for char in code:
            if char == '?':
                new_comb += rep[pos]
                pos +=1
            else:
                new_comb += char
        combinations.append(new_comb)
    return combinations

def find_pattern(data):
    for i in range(1, len(data)+1):
        length = len(data)
        options = set(data.replace('?', ''))
        full = math.floor(length / i)
        mod = length % i
        code = data[:i]
        
        codes = prepare_combinations(code, options)
        
        for code in codes:    
            pattern = code*full + code[:mod]
            
            no_match = False
            for index, d in enumerate(data):
                if d=='?':
                    continue
                if pattern[index]!=d:
                    no_match=True
                    if data[index]!='?':
                        skip = True
                        break
                        
            if skip:
                break
            
            if not no_match:
                return int(i)
            
    return 1


def find_pattern_part2(data):
    for i in range(1, len(data)+1):
        code = data[:i]
        code_size = len(code)
        how_many_questions = code.count('?')
        question_chars = list('?'*how_many_questions)
        solution = True
        question_counter = -1
        for index, d in enumerate(data):
            
            mod = index % code_size
            if code[mod] == "?":
                question_counter += 1
            if d == '?':
                continue
            
            if code[mod] == "?":
                question_pos = question_counter % how_many_questions
                if question_chars[question_pos] == "?":
                    question_chars[question_pos] = d
                else:
                    if question_chars[question_pos] != d:
                        solution = False
                        break
            else:       
                if code[mod] != d:
                    solution = False
                    break
                
        if solution:
            return int(i)

    return 1

def part1(data: list[list[str]]) -> int:
   return sum(find_pattern(d) for d in data)
    

def part2(data: list[list[str]]) -> int:
    one_line = ''
    for d in data:
        one_line += d
    return find_pattern_part2(one_line)
                 
if __name__ == "__main__":
    data = read_file()
    #print(part1(data))
    print(part2(data))
    