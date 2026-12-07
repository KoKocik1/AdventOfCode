from pathlib import Path

data_file = Path(__file__).parent / 'data.txt'

def read_file() -> list[list[str]]:
    with data_file.open() as f:
        return [line.strip() for line in f]


def find_pattern(data):
    for i in range(1, len(data)+1):
        code = data[:i]
        code_size = len(code)
        how_many_questions = code.count('?')
        question_chars = ["?"] * how_many_questions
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

    return len(data)

def part1(data: list[list[str]]) -> int:
   return sum(find_pattern(d) for d in data)
    

def part2(data: list[list[str]]) -> int:
    one_line = "".join(data)
    return find_pattern(one_line)
                 
if __name__ == "__main__":
    data = read_file()
    print(part1(data))
    print(part2(data))
    