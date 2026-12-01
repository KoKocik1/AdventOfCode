from pathlib import Path
from collections import Counter
from math import prod

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[int]:
    with data_file.open() as f:
        return [int(line) for line in f]

def top_scores(data) -> int:
    return prod(int(key) for key, _ in data)

def part1(data) -> int:
    ids = Counter(data)
    most_common = ids.most_common(3)
    return top_scores(most_common)

def part2(data) -> int:
    ids = Counter(data)
    least_common = ids.most_common()[-3:]
    return top_scores(least_common)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    