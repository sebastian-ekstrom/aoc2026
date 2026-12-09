import sys

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def check_neighbors(grid, x, y):
    open_neighbors = ""
    connected_neighbors = ""
    if y > 0 and grid[y-1][x] in ".|7F":
        open_neighbors += "N"
        if grid[y-1][x] != ".":
            connected_neighbors += "N"
    if y < len(grid) - 1 and grid[y+1][x] in ".|JL":
        open_neighbors += "S"
        if grid[y+1][x] != ".":
            connected_neighbors += "S"
    if x > 0 and grid[y][x-1] in ".-FL":
        open_neighbors += "W"
        if grid[y][x-1] != ".":
            connected_neighbors += "W"
    if x < len(grid[0]) - 1 and grid[y][x+1] in ".-7J":
        open_neighbors += "E"
        if grid[y][x+1] != ".":
            connected_neighbors += "E"
    return (open_neighbors, connected_neighbors)

filename = sys.argv[1]
with open(filename) as file:
    grid = [[char for char in line.strip()] for line in file]

new_trace = {"NS": "|", "WE": "-", "NW": "J", "NE": "L", "SW": "7", "SE": "F"}

new_traces = 1
while new_traces > 0:
    new_traces = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != ".":
                continue
            open_neighbors, connected_neighbors = check_neighbors(grid, x, y)
            if len(connected_neighbors) == 2:
                new_traces += 1
                grid[y][x] = new_trace[connected_neighbors]
                printd(f"place {new_trace[connected_neighbors]} at {(x, y)}")
            elif len(open_neighbors) == 2:
                new_traces += 1
                grid[y][x] = new_trace[open_neighbors]
                printd(f"place {new_trace[open_neighbors]} at {(x, y)}")
    if debug:
        for y in range(len(grid)):
            print("".join(grid[y]))
        input()


costs = { "#": 0, ".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13 }
total_cost = 0
for y in range(len(grid)):
    for x in range(len(grid[0])):
        total_cost += costs[grid[y][x]] * (1 + y + 1000 * x)
print(total_cost)
