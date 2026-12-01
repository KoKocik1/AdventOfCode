from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file():
    data=[]
    with open(data_file, "r") as f:
        for x in f:
            data.append(x.replace('\n', ''))
    return data

def part1():
    ids = dict()
    data = read_file()
    for x in data:
        if not x in ids:
            ids[x] = 1
        else:
            ids[x] += 1
    
    sort = dict(sorted(ids.items(),
            key=lambda item: item[1], reverse=True))
    
    index=0
    score=1
    for key, value in sort.items():
        score*=int(key)
        index+=1
        if index==3:
            break
    return score
        

def part2():
    ids = dict()
    data = read_file()
    for x in data:
        if not x in ids:
            ids[x] = 1
        else:
            ids[x] += 1

    sort = dict(sorted(ids.items(),
                       key=lambda item: item[1], reverse=False))

    index = 0
    score = 1
    for key, value in sort.items():
        score *= int(key)
        index += 1
        if index == 3:
            break
    return score
                 
if __name__ == "__main__":
    print(part1())
    print(part2())
    