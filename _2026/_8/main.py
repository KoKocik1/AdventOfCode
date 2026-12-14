from pathlib import Path
from math import ceil, sqrt, floor
from tqdm import tqdm
data_file = Path(__file__).parent / 'data.txt'

class Step:
    def __init__(self,s,e,ss,ee):
        self.source_s=s
        self.source_e=e
        self.passwd_s=ss
        self.passwd_e=ee
        
def read_file() -> list[list[str]]:
    with data_file.open() as f:
        seed = f.readline().replace("Seed: ","").strip()
        start = int(f.readline().replace("Password start: ", ""))
        len=int(f.readline().replace("Password length: ", ""))
    return [seed, start, len]

def get_positions(passwd_start, passwd_end, passwd_len):
    s = passwd_start - passwd_len
    
    start = 0 if s<=0 else floor((sqrt(8*(passwd_start - passwd_len) + 1)-1)/2)
    end = floor((sqrt(8*(passwd_end - passwd_len) + 1)-1)/2)
    return start, end * 2
    
def part1(data: list[list[str]]) -> int:
    seed = data[0]
    passwd = {}
    for index, d in enumerate(data[0]):
        passwd[index]=d
    passwd_start = data[1] -1
    passwd_len = data[2]
    steps = []
    
    p_start = passwd_start
    p_end = passwd_start + passwd_len
    p_len = len(seed)
    while True:
        s, e = get_positions(p_start, p_end, p_len)
        steps.append(Step(s, e, p_start, p_end))
        if s ==0:
            break
        p_start = s
        p_end = e
    
    steps = steps[::-1]
    
    for s in steps:
        iteration = 0
        while True:
            new_s = s.source_s + iteration
            segment_end = new_s*2
            
            new_pos = (int(new_s*(new_s+1)/2) + p_len)
            for x in range(segment_end, new_s-1, -1):
                passwd[new_pos] = passwd[x]
                new_pos += 1
                
            if new_pos-1 < s.passwd_e:
                iteration += 1
            else:
                break
            # new_part = seed[:size]
            # passwd = passwd[1:] + new_part[::-1]
            # seed = passwd
            # #size+=1
    return "".join([(passwd[index]) for index in range(passwd_start,passwd_start+passwd_len)])
    return final_passwd[final_pos-1: final_pos-1 + passwd_len]
    

def part2(data: list[list[str]]) -> int:
    return part1(data)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    data[1] += 100000000000000
    print(part2(data))
    