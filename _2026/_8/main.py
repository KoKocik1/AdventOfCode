from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        seed = f.readline().replace("Seed: ","").strip()
        start = int(f.readline().replace("Password start: ", ""))
        len=int(f.readline().replace("Password length: ", ""))
    return [seed, start, len]
      
def part1(data: list[list[str]]) -> int:
    seed = data[0]
    passwd = data[0]
    passwd_start = data[1]
    passwd_len = data[2]
    
    iter = 0
    size = 1
    while len(passwd) < passwd_start + passwd_len:
        new_part = seed[iter:iter+size]
        passwd += new_part[::-1]
        seed = passwd
        iter+=1
        size+=1
        
    return passwd[passwd_start-1: passwd_start + passwd_len-1]
    

def part2(data: list[list[str]]) -> int:
    return part1(data)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    data[1] += 100000000000000
    print(part2(data))
    