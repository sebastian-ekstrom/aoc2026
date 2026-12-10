import sys
import heapq

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def calculate_distance_map(grid, target_positions):
    distance_map = {}
    visited_positions = set()
    for target_x, target_y in target_positions:
        distance = 0
        current_positions = {(target_x, target_y)}
        while len(current_positions) > 0:
            next_positions = set()
            for x, y in current_positions:
                if (x, y) in visited_positions:
                    continue
                visited_positions.add((x, y))
                distance_map[(x, y)] = distance
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    x2 = x + dx
                    y2 = y + dy
                    if grid[y2][x2] == "#":
                        continue
                    next_positions.add((x2, y2))
            distance += 1
            current_positions = next_positions
    return distance_map

def get_max_distance(positions, distance_map):
    return max(distance_map[position] for position in positions)

def steps_to_exit(grid, start_positions, end_positions, distance_map):
    # queue weight = nbr of steps + max distance to exit
    positions_queue = []
    start_position = tuple((x, y) for x, y in start_positions)
    distance = get_max_distance(start_position, distance_map)
    heapq.heappush(positions_queue, (distance, 0, start_position))
    visited_positions = {start_position}

    while len(positions_queue) > 0:
        weight, steps, position = heapq.heappop(positions_queue)
        # ~ printd(weight - steps, steps, position)
        steps += 1
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            moved_position = []
            for x, y in position:
                x2 = x + dx
                y2 = y + dy
                if grid[y2][x2] == "#":
                    moved_position.append((x, y))
                else:
                    moved_position.append((x2, y2))
            moved_position = tuple((x, y) for x, y in moved_position)

            if moved_position in visited_positions:
                continue
            visited_positions.add(moved_position)

            distance = get_max_distance(moved_position, distance_map)
            if distance == 0:
                printd(f"found all exits in {steps} steps")
                return steps

            heapq.heappush(positions_queue, (distance + steps, steps, moved_position))

    print("unable to reach all exits")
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
    end_positions = []
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == "@":
                start_positions.append((x, y))
            elif region[y][x] == "S":
                end_positions.append((x, y))

    distance_map = calculate_distance_map(region, end_positions)

    total = steps_to_exit(region, start_positions, end_positions, distance_map)
    printd(f"total {total} steps")
    result *= total

print(result)
