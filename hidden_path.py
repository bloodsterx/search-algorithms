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


def bfs(G) -> tuple[deque, bool]:
    x = int(START[0])
    y = int(START[1])

    fringe = deque() # first in first out 
    expanded = deque()

    fringe.append((x, y))

    while fringe:

        # -- expansion --
        curr_tile = fringe.popleft()
        x = curr_tile[0]
        y = curr_tile[1]
        type = G[y][x]

        # print(f"-- BFS expanded: {type} at {curr_tile} --")
        expanded.append(curr_tile)

        if type == "X":
            # expanded the goal tile! 
            # print(f"found goal at ({x, y})")
            return expanded, True

        # -- generation --

        for (dx, dy) in DIRECTIONS:
            curr_x = x + dx
            curr_y = y + dy

            if (curr_x < 0 or curr_x >= COLS) or (curr_y < 0 or curr_y >= ROWS):
                # OOM
                continue

            tile = G[curr_y][curr_x]

            if (curr_x, curr_y) in expanded:
                continue
            elif (curr_x, curr_y) in fringe:
                # should never see this, BFS always vists each node in fringe per layer once
                # ie; you'll never get to layer i and try to generate a node in layer i - 1 (it'll already be expanded)
                # print(f"BFS: already generated {tile}")
                continue


            match tile:
                # BFS uninformed - only care about walls and teleports (other edges)
                case "X" | "." | "M" | "B":
                    # found goal
                    fringe.append((curr_x, curr_y))

                case "W":
                    # wall
                    # continue?
                    # print("BFS: hit a wall")
                    pass

                case _:
                    # teleports
                    try:
                        num = int(tile)
                    except Exception:
                        print(f"UNKNOWN SYMBOL {tile}. Exiting")
                        return None

                    if num % 2:
                        # teleporter exit
                        pass
                    
                    else:
                        # teleporter entrance
                        pass

    return expanded, False
                
    
    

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
    print(f"{strategy} Search Initiated")
    config = extract_config(filename)
    
    global ROWS, COLS
    COLS, ROWS = int(config["dims"][0]), int(config["dims"][1])

    global START
    START = config["s0"]

    # print(ROWS, COLS)

    G = config["map"]
    # print(config)

    expanded, status = bfs(G)
    expand_order = ""
    while expanded:
        v = expanded.popleft()
        expand_order += f"{str(v)},"
    
    expand_order = expand_order[:-1]
    print(f"Expanded: {expand_order}")

    if status:
        print(f"Path Found: [{expand_order}]")
        print("taking this path will cost x willpower")
    else:
        print("NO PATH FOUND!")
        

    return

if __name__ == '__main__':   
    if len(sys.argv) < 3:
        # You can modify these values to test your code
        strategy = 'BFS'
        filename = 'example1.txt'
    else:
        strategy = sys.argv[1]
        filename = sys.argv[2]
    main(strategy, filename)