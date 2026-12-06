from collections import defaultdict, deque
import math

def bfs(grid:defaultdict[int,list[int]], starts:list[int])->dict[int,int]:
    
    q:deque[int] = deque(starts)

    distances:dict[int,int] = {}
    for x in grid:
        distances[x] = -1
    
    for start in starts:
        distances[start] = 0
    while q:
        cur:int = q.popleft()
        cur_dist:int = distances[cur]
        if (distances[cur]<cur_dist): continue
        for neigh in grid[cur]:
            
            new_dist = cur_dist+1
            if (distances[neigh]  != -1):
                continue
            distances[neigh] = new_dist
            q.append(neigh)

    return distances
            
        


def part1(f:str):
    raw_connect = open(f,"r").read().split("\n")[:-1]
        

    light_grid:defaultdict[int,list[int]] = defaultdict(list[int])


    for r_c in raw_connect:
        primary, connections = r_c.split("-")
        for c in connections.split(','):
            light_grid[int(primary)].append(int(c))
            light_grid[int(c)].append(int(primary))
    
    starts:list[int] = []
    for x in light_grid:
        if len(light_grid[x]) == 2:
            starts.append(x)
    distances = bfs(light_grid,starts)


    # 3 connections are edges, 2 connections are corners, 4 connections are inner.
    # bfs from each corner, whichever 4 connection is the distance of the width of the square from the centre (taxicab) is the centre
    keyval_arr:list[tuple[int,int]] = [(distances[key],key) for key in distances]
        
    return sorted(keyval_arr,key=lambda x:x[0], reverse=True)[0][1]



def part2(f:str):
    
    raw_connect = open(f,"r").read().split("\n")[:-1]
        

    light_grid:defaultdict[int,list[int]] = defaultdict(list[int])
    
    

    for r_c in raw_connect:
        primary, connections = r_c.split("-")
        for c in connections.split(','):
            light_grid[int(primary)].append(int(c))
            light_grid[int(c)].append(int(primary))
    
    positions:list[tuple[int,int]] = [(47,30),(29,59),(56,35)] # 1, 2, 3

    for x in range(3):
        # 1-3 distances
        distances = bfs(light_grid,[x+1])
        print(f"{x}: {distances[7]}")
        X = positions[x][0] + positions[x][1]
        Y = positions[x][0] - positions[x][1]
        
    #example:
    # 1 -> 2, 3
    # 2->3, 4
    # 3->1, 1

    # 1-> 7, 3
    # 2-> 7, 2
    # 3-> 7, 2
    

    # real,
    # 1 -> 2, 57
    # 2 -> 3, 51
    # 3 -> 1, 14


if __name__ == "__main__":
    #print(part1("main.in"))
    #print(part2("main.in"))
    #print(part1("2026/inputs/06.txt"))
    print(part2("2026/inputs/06.txt"))
