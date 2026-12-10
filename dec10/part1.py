import sys

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def steps_to_exit(grid, start_x, start_y):
    current_positions = [(start_x, start_y)]
    visited_positions = set()

    steps = 0
    while len(current_positions) > 0:
        next_positions = []
        steps += 1
        for x, y in current_positions:
            visited_positions.add((x, y))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                x2 = x + dx
                y2 = y + dy
                if (x2, y2) in visited_positions:
                    continue
                if grid[y2][x2] == "#":
                    continue
                if grid[y2][x2] == "S":
                    printd(f"found exit at {(x2, y2)}")
                    printd(f"{steps} steps")
                    return steps
                next_positions.append((x2, y2))
        current_positions = next_positions

    print("unable to find exit")
    return 0

filename = sys.argv[1]
with open(filename) as file:
    grid = [[char for char in line.strip()] for line in file]

regions = []
current_region = []
for row in grid:
    if len(row) > 0:
        current_region.append(row)
    else:
        regions.append(current_region)
        current_region = []
if len(current_region) > 0:
    regions.append(current_region)

result = 1
for region in regions:
    if (debug):
        for row in region:
            print("".join(row))
    start_positions = []
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == "@":
                start_positions.append((x, y))

    total = 0
    for start_x, start_y in start_positions:
        total += steps_to_exit(region, start_x, start_y)
    printd(f"total {total} steps")
    result *= total

print(result)
