import re
from pathlib import Path

from _2026._5.buttons import *


data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return f.read().replace('[','').replace(']','').split(' ')


BUTTONS = {
    'oct': click_oct,
    '': click_A,
    '*': click_multiplyA,
    'bksp': click_bksp,
    '->': click_AtoB,
    '/': click_divideA
}
CAN_BE_FIRST = ['', '->']

def normalise(input):
    #  [re.sub(r'[0-9]+', '', i) for i in input]
    output = []
    for value in input:
        args = {}
        
        if value in ('oct', 'bksp'):
            output.append([value, args])
            continue
        
        if '>' in value:
            s = value.split('->')
            args['a']= int(s[0])
            args['b']= int(s[1])
        else:
            args['a'] = int(re.sub(r'[^0-9]+', '', value))
            
        value = re.sub(r'[0-9]+', '', value)
        
        output.append([value,args])
    return output
        

def calculate_step(act_level, score, options, steps):
    steps.add(score)
    
    if act_level == 3:
        return
    
    act_level += 1
    for o in options:
        time = BUTTONS[o[0]](score, **o[1])
        calculate_step(act_level, time, options, steps)


def calculate_step2(score, options, steps):

    calculations = []
    calculations.append(score)
    
    for calculation in calculations:
        for o in options:
            time = BUTTONS[o[0]](calculation, **o[1])
            if time not in steps:
                calculations.append(time)
                steps.add(time)
    
def part1(data: list[list[str]]) -> int:
    steps = set()
    calculate_step(0, 0, data, steps)
    # steps = sorted(steps)
    return sum(steps)
    

def part2(data: list[list[str]]) -> int:
    steps = set()
    calculate_step2(0, data, steps)
    # steps = sorted(steps)
    return sum(steps)
                 
if __name__ == "__main__":
    data = normalise(read_file())
    print(part1(data))
    print(part2(data))
    