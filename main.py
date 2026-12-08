from enum import Enum
import re
from collections import deque

class Otp(Enum):
    FROM= 1
    BETWEEN = 2


class Operation:
    vals:list[str]
    tp:Otp
    seen:int
        
    def __init__(self, tp:Otp, vals:list[str]):
        self.vals = vals
        self.tp = tp
        self.seen = 0
def execute_operation(coords:dict[str,tuple[int,int]], op:Operation)->dict[str,tuple[int,int]]:
    if (op.tp == Otp.BETWEEN):
        
        orig = coords.get(op.vals[1])
        orig2 = coords.get(op.vals[2])
        dest = op.vals[0]
        reverse = False
        # only one of two cases is possible here, so should be fine.
        if (orig is None):
            orig = coords[op.vals[0]]
            dest = op.vals[1]
            reverse = True
        if (orig2 is None):
            orig2 = orig
            orig = coords[op.vals[0]]
            dest = op.vals[2]
            reverse = True
        
        if (not reverse):
            coords[dest] = (
                    (orig[0]+orig2[0])//2,
                    (orig[1]+orig2[1])//2
            )
        else:
            coords[dest] = (
                (orig[0]*2)-orig2[0],
                (orig[0]*2)-orig2[0],
            )


    else: # will need to check backwards logic
        orig = coords.get(op.vals[3])
        dest = op.vals[0]
        fctr = 1
        if (orig is None):
            dest = op.vals[3]
            orig = coords[op.vals[0]]
            fctr = -1
        coords[dest] = (
                orig[0]+(int(op.vals[1])*fctr),
                orig[1]+(int(op.vals[2])*fctr)
        )
    return coords


def part1(f:str):
    dataset = open(f,"r").read().split("\n")
    _=dataset.pop() # split creates an empty string at end
    
    ops:deque[Operation] = deque([])

    coords:dict[str,tuple[int,int]] = {}

    for line in dataset:
        p = r"(.+) is at (\d+),(\d+)"
        x=re.search(p,line)
        if (x is not None):
            coords[x.group(1)] = (int(x.group(2)),int(x.group(3)),)
            continue

        p = r"(.+) is (.\d+),(.\d+) from (.+)"
        x=re.search(p,line)
        if (x is not None):
            op = Operation(Otp.FROM,[x.group(1),x.group(2),x.group(3),x.group(4)])
            ops.append(op)    
            continue

        p = r"(.+) is between (.+) and (.+)"
        x=re.search(p,line)
        if (x is not None):
            op = Operation(Otp.BETWEEN,[x.group(1),x.group(2),x.group(3)])
            ops.append(op)
            continue

        print("should never arrive here")
    
    while ops:
        cur_op = ops.popleft()
        if (cur_op.tp == Otp.BETWEEN and (cur_op.vals[1] in coords.keys() and cur_op.vals[2] in coords.keys())):
            coords = execute_operation(coords,cur_op)
        elif (cur_op.tp == Otp.FROM and (cur_op.vals[3] in coords.keys())):
            coords = execute_operation(coords,cur_op)
        else:
            ops.append(cur_op)
            continue
        #if here, then op went thru
        if cur_op.vals[0] == "SHOVEL":
            break
    return coords["SHOVEL"]


def part2(f:str):
    # I KNEW IT I HAVE TO BE ABLE TO GO BACKWARDS DAMMIT
    dataset = open(f,"r").read().split("\n")
    _=dataset.pop() # split creates an empty string at end
    
    ops:deque[Operation] = deque([])

    coords:dict[str,tuple[int,int]] = {}

    for line in dataset:
        p = r"(.+) is at (\d+),(\d+)"
        x=re.search(p,line)
        if (x is not None):
            coords[x.group(1)] = (int(x.group(2)),int(x.group(3)),)
            continue

        p = r"(.+) is (.\d+),(.\d+) from (.+)"
        x=re.search(p,line)
        if (x is not None):
            op = Operation(Otp.FROM,[x.group(1),x.group(2),x.group(3),x.group(4)])
            ops.append(op)    
            continue

        p = r"(.+) is between (.+) and (.+)"
        x=re.search(p,line)
        if (x is not None):
            op = Operation(Otp.BETWEEN,[x.group(1),x.group(2),x.group(3)])
            ops.append(op)
            continue

        print("should never arrive here")
    
    while ops:
        cur_op = ops.popleft()
        
        if (cur_op.tp == Otp.BETWEEN and sum([cur_op.vals[0] in coords.keys(), cur_op.vals[1] in coords.keys(),cur_op.vals[2] in coords.keys()])>=2):
            coords = execute_operation(coords,cur_op)
        elif (cur_op.tp == Otp.FROM and (cur_op.vals[3] in coords.keys() or cur_op.vals[0] in coords.keys())):
            coords = execute_operation(coords,cur_op)
        else:
            if (cur_op.seen != 10): continue
            cur_op.seen += 1
            ops.append(cur_op)
            continue
        #if here, then op went thru
        if "X" in cur_op.vals:
            break
    print(coords)
    return coords["X"]


if __name__ == "__main__":
    #print(part1("main.in"))
    print(part2("main.in"))
    print(part1("2026/inputs/07.txt"))
    print(part2("2026/inputs/07.txt"))
