import sys
from collections import deque
from time import sleep

DIRECTIONS = [
    (-1, 0), # LEFT
    (1, 0), # RIGHT
    (0, -1), # UP
    (0, 1), # DOWN
    
] # (x, y) from top left

class SearchGraph:
    def __init__(self, g: list[list[str]], rows, cols, start):
        self.g = g
        self.rows = rows
        self.cols = cols
        self.start = start
        self.tp = {} # [(), ()]
        self.path_cost = 0
        self.expanded = []
        self.path = []

    def find_tps(self):
        """ quadratic scan of map to find the teleporter locations """ 
        for i in range(self.rows):
            for j in range(self.cols):
                tile = self.g[i][j]
                if tile.isdigit() and int(tile) % 2 != 0:
                    # odd
                    self.tp[tile] = [(j, i)]

                    if str(int(tile) + 1) in self.tp:
                        # exit already found, append to complete the entrance-exit tuple
                        self.tp[tile].append(self.tp[str(int(tile) + 1)][0])

                elif tile.isdigit():
                    # even
                    self.tp[tile] = [(j, i)]

                    if str(int(tile) - 1) in self.tp:
                        self.tp[str(int(tile) - 1)].append((j, i))


    def calc_cost(self):
        cost = 0
        for i in range(1, len(self.path)):
            prev = self.path[i - 1]
            curr = self.path[i]
            prev_tile = self.g[prev[1]][prev[0]]
            curr_tile = self.g[curr[1]][curr[0]]

            # teleport transition costs 0
            if prev_tile.isdigit() and int(prev_tile) % 2 != 0:
                continue

            if curr_tile == "M":
                cost += 2
            elif curr_tile == "B":
                cost += 3
            else:
                cost += 1
        return cost


def dfs(G: SearchGraph):
    fringe = deque()
    fringe.append(G.start)
    expanded_set = set()
    expanded_order = []
    in_fringe = {G.start}
    parent = {G.start: None}

    while fringe:
        # expansion and exploration
        node = fringe.pop()
        in_fringe.discard(node)
        x, y = node
        tile = G.g[y][x]

        if node in expanded_set:
            continue

        expanded_set.add(node)
        expanded_order.append(node)
        
        if tile == "X":
            path = []
            cur = node

            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            
            path.reverse()
            G.expanded = expanded_order
            G.path = path
            return True

        neighbours = []
        # generation
        if tile.isdigit() and int(tile) % 2 != 0 and tile in G.tp and len(G.tp[tile]) == 2:
            neighbours.append(G.tp[tile][1])
        else:
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy

                if 0 <= nx < G.cols and 0 <= ny < G.rows:
                    if G.g[ny][nx] != "W":
                        neighbours.append((nx, ny))
        
        for nb in neighbours:
            if nb not in expanded_set and nb not in in_fringe:
                fringe.append(nb)
                in_fringe.add(nb)
                parent[nb] = node

    G.expanded = expanded_order
    G.path = []
    return False

def bfs(G: SearchGraph):

    fringe = deque()
    fringe.append(G.start)
    expanded_set = set()
    expanded_order = []
    in_fringe = {G.start}
    parent = {G.start: None}

    while fringe:
        node = fringe.popleft()
        in_fringe.discard(node)
        x, y = node

        if node in expanded_set:
            continue
        expanded_set.add(node)
        expanded_order.append(node)

        tile = G.g[y][x]
        if tile == "X":
            path = []
            cur = node
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            G.expanded = expanded_order
            G.path = path
            return True

        neighbours = []
        if tile.isdigit() and int(tile) % 2 != 0 and tile in G.tp and len(G.tp[tile]) == 2:
            # standing at tp entrance, the only move is teleporting to exit
            neighbours.append(G.tp[tile][1])
        else:
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < G.cols and 0 <= ny < G.rows:
                    if G.g[ny][nx] != "W":
                        neighbours.append((nx, ny))
        
        for nb in neighbours:
            if nb not in expanded_set and nb not in in_fringe:
                # find child of nb, set nb as parent of child and add child to fringe
                fringe.append(nb)
                in_fringe.add(nb)
                parent[nb] = node

    G.expanded = expanded_order
    G.path = []
    return False
                
    
    

def extract_config(filename):
    with open(filename, "r") as f:
        dims = f.readline().split("x")
        start_coords = f.readline().split("-")
        map = f.readlines()

    return {
        "dims": (dims[0], dims[1].strip()),
        "s0": (start_coords[0], start_coords[1].strip()[0]),
        "map": [[tile for tile in x.strip()] for x in map]
    }





def main(strategy, filename):
    match strategy:
        case "B":
            print(f"{strategy}FS Search Initiated")
    config = extract_config(filename)

    cols, rows = int(config["dims"][0]), int(config["dims"][1])
    start = config["s0"]
    g = config["map"]

    G = SearchGraph(g, rows, cols, start)
    G.find_tps()

    found = bfs(G)

    expanded_str = "".join(f"({x}, {y})" for x, y in G.expanded)
    print(f"Expanded: {expanded_str}")

    if found:
        path_str = ", ".join(f"({x}, {y})" for x, y in G.path)
        print(f"Path Found: [{path_str}]")
        cost = G.calc_cost()
        print(f"Taking this path will cost: {cost} Willpower")
    else:
        print("NO PATH FOUND!")

    return

if __name__ == '__main__':   
    if len(sys.argv) < 3:
        # You can modify these values to test your code
        strategy = 'BFS'
        filename = 'tests/no_path.txt'
    else:
        strategy = sys.argv[1]
        filename = sys.argv[2]
    main(strategy, filename)