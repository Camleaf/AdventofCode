from collections import defaultdict





def get_most_common(count:defaultdict[int,int])->list[tuple[int,int]]:
    ret:list[tuple[int,int]] = []

    for key in count.keys():
        ret.append((key,count[key],))


    return list(sorted(ret,key=lambda x:x[1],reverse=True))


def part1():
    dataset = open("2026/inputs/01.txt","r").readlines()
    total = 1
    
    count:defaultdict[int,int] = defaultdict(int)

    for line in dataset:
        count[int(line)] += 1


    idx:int = 0;
    for [key,line] in get_most_common(count):
        if (idx >= 3): break
        total *= key

        idx +=1

    return total


def part2():
    dataset = open("2026/inputs/01.txt","r").readlines()
    total = 1
    
    count:defaultdict[int,int] = defaultdict(int)

    for line in dataset:
        count[int(line)] += 1

    idx:int = 0;
    for [key,line] in get_most_common(count)[::-1]:
        if (idx >= 3): break
        total *= key
        idx += 1

    return total


if __name__ == "__main__":
    print(part1())
    print(part2())
