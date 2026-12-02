from collections import Counter, defaultdict




def part1():
    program = open("2026/inputs/02.txt","r").read()[:-1] # get rid of \n char at end of input

    
    waypoint_map = {
        "r":1,
        "o":2,
        "y":3,
        "g":4,
        "b":5,
        "v":6,
    }


    total:int = 0 # current index, also total distance travelled
    current = "r"
    
    for waypoint in program:
        a = waypoint_map[current]
        b = waypoint_map[waypoint]
        if (a==b):
            total += 6
        elif (a < b):
            total += b-a
        else:
            total += b + 6-a

        current = waypoint

    return total


print_map = {
    0:"r",
    1:"o",
    2:"y",
    3:"g",
    4:"b",
    5:"v",
}

def part2():
    program = open("2026/inputs/02.txt","r").read()[:-1]
    waypoint_map = {
        "r":0,
        "o":1,
        "y":2,
        "g":3,
        "b":4,
        "v":5,
    }
    
    counter = {
        i:0 for i,x in enumerate(waypoint_map)
    }

    for wp in program:
        counter[waypoint_map[wp]] += 1

    


    total:int = 0 # current index, also total distance travelled
    current = waypoint_map["r"]
    waypoints_searched = 0
    while True:
        idx = current
        for i in range(6):
            idx %= 6
            if (counter[idx] == 0): 
                idx -= 1
                continue
            
            a = current
            b = idx
            if (a==b):
                total += 6
            elif (a < b):
                total += b-a
            else:
                total += b + 6-a

            waypoints_searched += 1
            counter[idx] -= 1
            current = idx 
            break;

        if waypoints_searched >= len(program): break
    return total


if __name__ == "__main__":
    print(part1())
    print(part2())
