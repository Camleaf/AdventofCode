
from grid import UP, DOWN, LEFT, RIGHT, CLOCKWISE_DIRS, Grid  


def part1(f:str):
    grid = Grid(open(f,"r").read())
    
    trees = list(grid.get_val_indicies("#"))
    

    squares = 0

    for [row,col] in trees:
        i = 1
        while grid.in_bounds(row+i,col+i):
            if grid.get_node_val(row+i,col) == "#" \
                and grid.get_node_val(row,col+i) == "#" \
                and grid.get_node_val(row+i,col+i) == "#":
                squares += 1
            i += 1
    

    return squares 


def part2(f:str):
    program = open(f,"r").read()[:-1]
        
    total = 0

    return total


if __name__ == "__main__":
    print(part1("2026/inputs/03.txt"))
    print(part2("2026/inputs/03.txt"))
