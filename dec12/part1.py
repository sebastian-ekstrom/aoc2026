import sys
import heapq
from collections import defaultdict

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

NORTH = 0
WEST = 1
SOUTH = 2
EAST = 3
def invert_dir(direction):
    return (direction + 2) % 4

def expand_grid(map_grid, maps):
    size1 = len(map_grid)
    size2 = len(maps["T"])
    expanded_grid = [["." for _ in range(size1 * size2)] for _ in range(size1 * size2)]
    for y1 in range(size1):
        for y2 in range(size2):
            for x1 in range(size1):
                for x2 in range(size2):
                    expanded_grid[y1 * size2 + y2][x1 * size2 + x2] = maps[map_grid[y1][x1]][y2][x2]
    return expanded_grid

def find_mundane_distance(grid, start, end):
    x_start, y_start = start
    x_end, y_end = end
    current_positions = {(x_start, y_start)}
    visited_positions = set()
    steps = 0
    while len(current_positions) > 0:
        next_positions = set()
        for x, y in current_positions:
            if x == x_end and y == y_end:
                return steps
            visited_positions.add((x, y))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                x2 = x + dx
                y2 = y + dy
                if (x2, y2) in visited_positions:
                    continue
                if x2 < 0 or x2 >= len(grid[0]) or y2 < 0 or y2 >= len(grid):
                    continue
                if grid[y2][x2] == "#":
                    continue
                next_positions.add((x2, y2))
        current_positions = next_positions
        steps += 1
    return -1

def find_recursive_distance(room_name, entrance_dir, exit_dir, distances, maps, recursion_step):
    if (room_name, recursion_step) in distances and (entrance_dir, exit_dir) in distances[(room_name, recursion_step)]:
        return distances[(room_name, recursion_step)][(entrance_dir, exit_dir)]

    grid = maps[room_name]
    # ~ if debug:
        # ~ directions = "nwse"
        # ~ print(f"room {room_name}, recursion level {recursion_step}: {directions[entrance_dir]} - {directions[exit_dir]}")
        # ~ for line in grid:
            # ~ print(line)
        # ~ if recursion_step < 0:
            # ~ exit()
    size = len(grid) - 1
    middle = size // 2
    entrances = {NORTH: (middle, 0), SOUTH: (middle, size), WEST: (0, middle), EAST: (size, middle)}

    x_start, y_start = entrances[entrance_dir]
    x_end, y_end = entrances[exit_dir]
    current_positions = [(0, x_start, y_start, entrance_dir)]
    visited_positions = set()
    while len(current_positions) > 0:
        steps, x, y, dir1 = heapq.heappop(current_positions)
        if x == x_end and y == y_end:
            distance = find_recursive_distance(grid[y][x], dir1, exit_dir, distances, maps, recursion_step - 1)
            if distance > 0:
                steps += distance
                distances[(room_name, recursion_step)][(entrance_dir, exit_dir)] = steps
                return steps
        visited_positions.add((x, y))
        for dir2, dx, dy in [(WEST, -1, 0), (EAST, 1, 0), (NORTH, 0, -1), (SOUTH, 0, 1)]:
            x2 = x + dx
            y2 = y + dy
            if (x2, y2) in visited_positions:
                continue
            if x2 < 0 or x2 >= len(grid[0]) or y2 < 0 or y2 >= len(grid):
                continue
            distance = find_recursive_distance(grid[y][x], dir1, dir2, distances, maps, recursion_step - 1)
            if distance == -1:
                continue
            heapq.heappush(current_positions, (steps + distance + 1, x2, y2, invert_dir(dir2)))
        steps += 1

    distances[(room_name, recursion_step)][(entrance_dir, exit_dir)] = -1
    return -1


maps_recursive = {}
maps_mundane = {}
for line in lines:
    if len(line) == 0:
        if len(map_recursive) > 0:
            maps_recursive[name] = map_recursive
        if len(map_recursive) > 0:
            maps_mundane[name] = map_mundane
    elif line.startswith("Room"):
        name = line[-3]
        map_recursive = []
        map_mundane = []
    elif line[0] == "#" or line[0] == ".":
        map_mundane.append(line)
    else:
        map_recursive.append(line)

maps_recursive[name] = map_recursive
maps_mundane[name] = map_mundane

if debug:
    no_dir_exit = [[], [], [], []]

room_distances = defaultdict(dict)
for name, grid in maps_mundane.items():
    size = len(grid) - 1
    middle = size // 2
    entrances = {NORTH: (middle, 0), SOUTH: (middle, size), WEST: (0, middle), EAST: (size, middle)}
    distances = {}
    for n1 in range(3):
        for n2 in range(n1 + 1, 4):
            dist = find_mundane_distance(grid, entrances[n1], entrances[n2])
            distances[(n1, n2)] = dist
            distances[(n2, n1)] = dist
    room_distances[(name, 0)] = distances

    if debug:
        for n1 in range(4):
            total = 0
            for n2 in range(4):
                if n1 == n2:
                    continue
                total += distances[(n1, n2)]
            if total == -3:
                no_dir_exit[n1].append(name)

if debug:
    directions = "nwse"
    for n in range(4):
        print(f"no {directions[n]} exit: {''.join(sorted(no_dir_exit[n]))}")

    non_recursive_check = False
    if non_recursive_check:
        steps = 2
        grid = maps_recursive["T"]
        for _ in range(steps - 1):
            grid = expand_grid(grid, maps_recursive)
        grid = expand_grid(grid, maps_mundane)
        size = len(grid) - 1
        middle = size // 2
        print(find_mundane_distance(grid, (0, middle), (size, middle)))
        print(find_recursive_distance("T", WEST, EAST, room_distances, maps_recursive, steps))
        exit()

print(find_recursive_distance("T", WEST, EAST, room_distances, maps_recursive, 9))
