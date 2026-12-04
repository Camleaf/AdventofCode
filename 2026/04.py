
import math
import re

def is_tileable(barcode:str, tile:str):

    tiled = (tile * math.ceil(len(barcode)/len(tile)))[:len(barcode)]

    barcode = barcode.replace("?",".") # turn into regex pattern
    
    found = len(re.findall(barcode,tiled)) != 0

    return found

def merge_individual(target:str, m:str)->tuple[bool,str]:
    res:str = ""
    is_good:bool = True
    for [t_letter,m_letter] in zip(target,m):
        if t_letter == "?":
            res += m_letter
        elif m_letter == "?":
            res += t_letter
        elif m_letter != t_letter:
            is_good = False
            break
        else:
            res += t_letter # they are equal so doesn't matter
    return (is_good,res)
        

# true if mergeable, false else
def build_merge_groups(barcode:str,group_width:int) -> bool:
    
    merged:str = "?"*group_width
    for i in range(math.ceil(len(barcode)/group_width)):
        group = ""
        for j in range(i*group_width,(i+1)*group_width):
            if (len(barcode) <= j):
                group += "?"
                continue
            group += barcode[j]
        [is_good, merged] = merge_individual(merged,group) 
        if (not is_good):
            return False

    if (not is_tileable(barcode, merged)):
        return False
    return True


def part1(f:str):
    dataset = open(f,"r").read().split("\n")[:-1]
    instructions = 0
    
    for line in dataset:
        for i in range(1,len(line)+1):
            if (build_merge_groups(line,i)):
                instructions+=i
                break

    return instructions


def part2(f:str):
    dataset = list(open(f,"r").read())

    barcode = "".join([x for x in dataset if x != "\n"])
    for i in range(1,len(barcode)+1):
        if (build_merge_groups(barcode,i)):
            return i
    return -1 


if __name__ == "__main__":
    print(part1("2026/inputs/04.txt"))
    print(part2("2026/inputs/04.txt"))
