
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

def print_square(grid:Grid,square:list[tuple[int,int]]):
    newgrid = Grid(("."*grid.num_cols+"\n")*grid.num_rows)
    for [row,col] in square:
        newgrid.set_node_val(row,col,"#")
    newgrid.print(str)

def part2(f:str):
    grid = Grid(open(f,"r").read())
    
    trees = list(grid.get_val_indicies("#"))
    

    squares:set[frozenset[tuple[int,int]]] = set([])

    for i,[row,col] in enumerate(trees):
        for [o_row,o_col] in trees[i+1:]:
            coldiff = o_col - col # negative if to left, positive if to right
            rowdiff = o_row - row # always positive
            if (coldiff == 0 and rowdiff ==0): continue 
            
            # to right

            test_square = frozenset([
                (row,col),
                (o_row,o_col),
                (row+abs(coldiff),col+(rowdiff if coldiff <= 0 else -rowdiff)),
                (o_row+abs(coldiff),o_col+(rowdiff if coldiff <= 0 else -rowdiff))
            ])
            if (len(test_square)!=4): continue
            

            sq_good = True
            for pos in test_square:
                if not grid.in_bounds(pos[0],pos[1]):
                    sq_good = False
                    break

                if not grid.get_node_val(pos[0],pos[1]) == "#":
                    sq_good = False
                    break
            

            if (sq_good):
                prev_len = len(squares)
                squares.add(test_square) 

    return len(squares) 


if __name__ == "__main__":
    print(part1("2026/inputs/03.txt"))
    print(part2("2026/inputs/03.txt"))
