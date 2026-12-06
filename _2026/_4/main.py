from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [list(line.strip()) for line in f]
      
def part1(data: list[list[str]]) -> int:
    return 0
    

def part2(data: list[list[str]]) -> int:
    return 0
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    