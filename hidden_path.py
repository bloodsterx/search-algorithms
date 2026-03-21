import sys
from collections import deque
from time import sleep

DIRECTIONS = [
    (-1, 0), # LEFT
    (1, 0), # RIGHT
    (0, -1), # UP
    (0, 1), # DOWN
    
] # (x, y) from top left

"""
[
    [. W .],
    [B . M],
    [X . .],
]
"""

def dummy():
#     match tile:
#         case "X":
#             # found goal
            
#             break

#         case ".":
#             # normal path
#             print(".")
#             break 

#         case "W":
#             # wall
#             # continue?
#             print("W")

#             break

#         case "M":
#             # mud
#             print("M")

#             break

#         case "B":
#             # boulder
#             print("B")

#             break

#         case _:
#             # teleports
#             try:
#                 num = int(tile)
#             except Exception:
#                 print(f"UNKNOWN SYMBOL {tile}. Exiting")
#                 return -1

#             print(num)

#             if num % 2:
#                 # teleporter exit
#                 pass
            
#             else:
#                 # teleporter entrance
#                 pass
    pass
        

def bfs(G):
    x = int(START[0])
    y = int(START[1])

    fringe = deque() # first in first out 
    expanded = set()

    fringe.append((x, y))

    while fringe:

        # -- expansion --
        curr_tile = fringe.popleft()
        x = curr_tile[0]
        y = curr_tile[1]
        type = G[y][x]

        # print(f"-- BFS expanded: {type} at {curr_tile} --")

        if type == "X":
            # expanded the goal tile! 
            print(f"found goal at ({x, y})")
            return 0

        expanded.add(curr_tile)


        # -- generation --

        for (dx, dy) in DIRECTIONS:
            curr_x = x + dx
            curr_y = y + dy

            if (curr_x < 0 or curr_x >= COLS) or (curr_y < 0 or curr_y >= ROWS):
                # OOM
                continue

            # print(f"-- BFS: inspecting ({curr_x}, {curr_y}) --\n")

            tile = G[curr_y][curr_x]

            if (curr_x, curr_y) in expanded:
                # print(f"BFS: already expanded {tile}")
                continue
            elif (curr_x, curr_y) in fringe:
                # should never see this, BFS always vists each node in fringe per layer once
                # ie; you'll never get to layer i and try to generate a node in layer i - 1 (it'll already be expanded)
                print(f"BFS: already generated {tile}")
                continue


            match tile:
                # BFS uninformed - only care about walls and teleports (other edges)
                case "X" | "." | "M" | "B":
                    # found goal
                    fringe.append((curr_x, curr_y))
                    print(f"BFS generated: {tile}\n")

                case "W":
                    # wall
                    # continue?
                    print("BFS: hit a wall")

                case _:
                    # teleports
                    try:
                        num = int(tile)
                    except Exception:
                        print(f"UNKNOWN SYMBOL {tile}. Exiting")
                        return -1

                    print(num)

                    if num % 2:
                        # teleporter exit
                        pass
                    
                    else:
                        # teleporter entrance
                        pass

            # print(f"\n === next direction === \n")
            print(f"")
                
    
    

def extract_config(filename):
    with open(filename, "r") as f:
        dims = f.readline().split("x")
        start_coords = f.readline().split("-")
        map = f.readlines()

    return {
        "dims": (dims[0], dims[1].strip()[0]),
        "s0": (start_coords[0], start_coords[1].strip()[0]),
        "map": [[tile for tile in x.strip()] for x in map]
    }


def main(strategy, filename):
    # TODO
    config = extract_config(filename)
    
    global ROWS, COLS
    COLS, ROWS = int(config["dims"][0]), int(config["dims"][1])

    global START
    START = config["s0"]

    print(ROWS, COLS)

    G = config["map"]
    print(config)

    bfs(G)

    return

if __name__ == '__main__':   
    if len(sys.argv) < 3:
        # You can modify these values to test your code
        strategy = 'B'
        filename = 'example1.txt'
    else:
        strategy = sys.argv[1]
        filename = sys.argv[2]
    main(strategy, filename)