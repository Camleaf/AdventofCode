from collections import defaultdict, deque
import math
import re

from enum import Enum

class Btype(Enum):
    ADD = 1
    MULT = 2
    DIV = 3
    OCT = 4
    BKSP = 5
    TRANSMUTE = 6

class Button:
    val1:int
    val2:int
    tp:Btype
        
    def __init__(self, tp:Btype, val1:int=0, val2:int=0, ):
        self.val1 = val1
        self.val2 = val2
        self.tp = tp

def apply_operation(bt:Button, val:int)->int:
    match (bt.tp):
        case Btype.ADD:
            return int(str(val) +str(bt.val1))
        case Btype.MULT:
            return val * bt.val1

        case Btype.DIV:
            return val // bt.val1

        case Btype.OCT:
            return int(oct(val)[2:])
        
        case Btype.BKSP:
            if (len(str(val)) == 1):
                return 0
            return int(str(val)[:-1])
        case Btype.TRANSMUTE:
            return int(str(val).replace(str(bt.val1),str(bt.val2)))

def build_buttons(raw_buttons:list[str])->tuple[list[Button],list[Button]]:

    buttons:list[Button] = []
    starters:list[Button] = []
    for rbutton in raw_buttons:
        b = rbutton[1:-1]
        
        if (b == "bksp"):
            buttons.append(Button(Btype.BKSP))
            continue

        if (b == "oct"):
            buttons.append(Button(Btype.OCT))
            continue

        if (len(b)==1): # append 
            buttons.append(Button(Btype.ADD,int(b)))
            starters.append(buttons[-1])
            continue

        if (b[0]=="*"): #multiplication
            buttons.append(Button(Btype.MULT,int(b[1])))
            continue

        if (b[0]=="/"): #division
            buttons.append(Button(Btype.DIV,int(b[1])))
            continue

        # last case has to be transmutation
        buttons.append(Button(Btype.TRANSMUTE,int(b[0]),int(b[3])))
        if (int(b[0])==0):
            starters.append(buttons[-1]) # can start from 0 if a 0->x transmutation
    return buttons,starters

def part1(f:str):
    raw_buttons = list(open(f,"r").read()[:-1].split(" "))
    buttons, starters = build_buttons(raw_buttons)
    
    total = 0
    numset:list[int] = list([])
    for starter in starters:
        num = apply_operation(starter,0)

        numset.append(num) 
        for button in buttons:
            num2 = apply_operation(button,num)
            numset.append(num2) 
            for button2 in  buttons:
                num3 = apply_operation(button2,num2)
                numset.append(num3) 
    return sum(set(numset))

def part2(f:str):
    raw_buttons = list(open(f,"r").read()[:-1].split(" "))
    buttons, starters = build_buttons(raw_buttons)
    
    total = 0
    numdict:defaultdict[int,int] = defaultdict(int)
    numset:list[int] = list([])
    

    for starter in starters:
        num = apply_operation(starter,0)
        queue:deque[int] = deque([])
        queue.append(num)
        
        while queue:
            num = queue.popleft()
            if (numdict[num] != 0):
                continue

            numdict[num] += 1

            for button in buttons:
                num2 = apply_operation(button,num)
                if (len(str(num2))>4): continue
                queue.append(num2)

        
    #print(numdict.keys())
    return sum(numdict.keys())

if __name__ == "__main__":
    #print(part1("main.in"))
    #print(part2("main.in"))
    print(part1("2026/inputs/05.txt"))
    print(part2("2026/inputs/05.txt"))
