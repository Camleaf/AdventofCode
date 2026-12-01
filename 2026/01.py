from collections import Counter, defaultdict



def part1():
    dataset = open("2026/inputs/01.txt","r").readlines()
    total = 1
    
    count:defaultdict[int,int] = defaultdict(int)

    for line in dataset:
        count[int(line)] += 1

    c = Counter(count)

    for [key,line] in c.most_common(3):
        total *= key

    return total


def part2():
    dataset = open("2026/inputs/01.txt","r").readlines()
    total = 1
    
    count:defaultdict[int,int] = defaultdict(int)

    for line in dataset:
        count[int(line)] += 1

    c = Counter(count)

    idx:int = 0;
    for [key,line] in c.most_common()[::-1]:
        if (idx >= 3): break
        total *= key
        idx += 1

    return total


if __name__ == "__main__":
    print(part1())
    print(part2())
