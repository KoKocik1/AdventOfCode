from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file():
    data=[]
    with open(data_file, "r") as f:
        for x in f:
            data.append(x.replace('\n', ''))
    return data

def find_occurences(data: list):
    ids = dict()
    for x in data:
        if not x in ids:
            ids[x] = 1
        else:
            ids[x] += 1
    return ids

def part1(data):
    ids = find_occurences(data)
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
        

def part2(data):
    ids = find_occurences(data)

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
    
    data = read_file()
    print(part1(data))
    print(part2(data))
    