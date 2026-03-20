import sys


class AdjacencyMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.vertices = rows*cols
        self.graph = [[]*(self.vertices)]*(self.vertices)


    def print_graph(self):
        for idx, row in enumerate(self.graph):
            if (idx + 1) % self.cols == 0:
                print()
            else:
                print(row, end="")


def extract_config(filename):
    with open(filename, "r") as f:
        dims = f.readline().split("x")
        start_coords = f.readline().split("-")
        map = f.readlines()

    return {
        "dims": (dims[0], dims[1].strip()[0]),
        "s0": (start_coords[0], start_coords[1].strip()[0]),
        "map": [x.strip() for x in map]
    }


def main(strategy, filename):
    # TODO
    G = AdjacencyMatrix(3,3)
    config = extract_config(filename)

    print(config)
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
