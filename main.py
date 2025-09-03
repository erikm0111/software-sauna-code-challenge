import sys
from grid import Grid
from path_walker import PathWalker

if __name__ == "__main__":
    filename = sys.argv[1]
    with open(filename) as f:
        lines = [line.rstrip("\n") for line in f.readlines()]
    grid = Grid(lines)
    result= PathWalker(grid).walk()
    print(result.path)
    print(result.letters)
