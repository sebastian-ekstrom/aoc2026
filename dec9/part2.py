import sys

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def check_neighbors(grid, x, y):
    open_neighbors = ""
    connected_neighbors = ""
    if x < len(grid[0]) - 1 and grid[y][x+1] in ".-7J":
        open_neighbors += "E"
        if grid[y][x+1] != ".":
            connected_neighbors += "E"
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
    return (open_neighbors, connected_neighbors)

def get_neighbor_coords(x, y, direction):
    offsets = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
    dx, dy = offsets[direction]
    return (x + dx, y + dy)

connected_traces = {}

def check_connection(grid, x0, y0, x1, y1, x2, y2):
    # (x0, y0), (x2, y2): two empty spots
    # (x1, y1): component adjacent to (x0, y0) to follow and see if it leads to (x2, y2)
    if (x1, y1) in connected_traces and connected_traces[(x1, y1)] == (x2, y2):
        return True
    if (x2, y2) in connected_traces and connected_traces[(x2, y2)] == (x1, y1):
        return True

    offsets = {"|": [(0, -1), (0, 1)], "-": [(-1, 0), (1, 0)], "J": [(-1, 0), (0, -1)],
                "L": [(1, 0), (0, -1)], "7": [(-1, 0), (0, 1)], "F": [(1, 0), (0, 1)]}
    visited = {(x0, y0)}
    x_cur = x1
    y_cur = y1
    while grid[y_cur][x_cur] != ".":
        visited.add((x_cur, y_cur))
        current_trace = grid[y_cur][x_cur]
        neighbors = [(x_cur + dx, y_cur + dy) for dx, dy in offsets[current_trace]]
        for x_next, y_next in neighbors:
            if (x_next, y_next) in visited:
                continue
            x_cur = x_next
            y_cur = y_next
            break
    connected_traces[(x0, y0)] = (x_cur, y_cur)
    connected_traces[(x_cur, y_cur)] = (x0, y0)
    return x_cur == x2 and y_cur == y2


filename = sys.argv[1]
with open(filename) as file:
    grid = [[char for char in line.strip()] for line in file]

new_trace = {"NS": "|", "EW": "-", "NW": "J", "EN": "L", "SW": "7", "ES": "F"}

new_traces = 1
remaining_traces = sum(row.count(".") for row in grid)
while new_traces > 0:
    new_traces = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != ".":
                continue
            open_neighbors, connected_neighbors = check_neighbors(grid, x, y)
            if len(connected_neighbors) == 2:
                new_traces += 1
                remaining_traces -= 1
                grid[y][x] = new_trace[connected_neighbors]
                printd(f"place {new_trace[connected_neighbors]} at {(x, y)}")
            elif len(open_neighbors) == 2:
                new_traces += 1
                remaining_traces -= 1
                grid[y][x] = new_trace[open_neighbors]
                printd(f"place {new_trace[open_neighbors]} at {(x, y)}")
            elif len(connected_neighbors) == 1:
                valid_directions = ""
                x1, y1 = get_neighbor_coords(x, y, connected_neighbors)
                for neighbor in open_neighbors:
                    if neighbor in connected_neighbors:
                        continue
                    x2, y2 = get_neighbor_coords(x, y, neighbor)
                    if not check_connection(grid, x, y, x1, y1, x2, y2):
                        valid_directions += neighbor
                if len(valid_directions) == 1:
                    new_connection = "".join(sorted(connected_neighbors + valid_directions))
                    new_traces += 1
                    remaining_traces -= 1
                    grid[y][x] = new_trace[new_connection]
                    printd(f"place {new_trace[new_connection]} at {(x, y)}")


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
