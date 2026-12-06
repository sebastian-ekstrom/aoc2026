import sys
from collections import defaultdict
from math import sqrt

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

edges = defaultdict(set)

for line in lines:
    node, neighbors = line.split("-")
    for neighbor in neighbors.split(","):
        edges[int(node)].add(int(neighbor))
        edges[int(neighbor)].add(int(node))

side = int(sqrt(len(edges))) - 1
corners = []
for node, neighbors in edges.items():
    if len(neighbors) == 2:
        corners.append(node)

grid = [[0 for _ in range(side + 1)] for _ in range(side + 1)]
positions = {}

for y in range(side + 1):
    for x in range(side + 1):
        next_node = 0
        if x == 0 and y == 0:
            # just pick an arbitrary corner as the top left
            next_node = corners[0]
            printd(f"top left corner: {next_node}")

        elif x == side and y == 0:
            # top right corner, correct node is unused neighbor of node to the left with two neighbors
            for candidate in edges[grid[y][x-1]]:
                printd(f"top right corner: candidate {candidate}")
                printd(f"edges = {len(edges[candidate])}, unused = {candidate not in positions}")
                if len(edges[candidate]) == 2 and candidate not in positions:
                    next_node = candidate
                    break

        elif y == 0:
            # top edge, correct node is unused neighbor of node to the left with three neighbors
            for candidate in edges[grid[y][x-1]]:
                printd(f"top edge: candidate {candidate}")
                printd(f"edges = {len(edges[candidate])}, unused = {candidate not in positions}")
                if len(edges[candidate]) == 3 and candidate not in positions:
                    next_node = candidate
                    break

        elif x == 0 and y == side:
            # bottom left corner, correct node is unused neighbor of node above with two neighbors
            for candidate in edges[grid[y-1][x]]:
                printd(f"bottom left corner: candidate {candidate}")
                printd(f"edges = {len(edges[candidate])}, unused = {candidate not in positions}")
                if len(edges[candidate]) == 2 and candidate not in positions:
                    next_node = candidate
                    break

        elif x == 0:
            # left edge, correct node is unused neighbor of node above with three neighbors
            for candidate in edges[grid[y-1][x]]:
                printd(f"left edge: candidate {candidate}")
                printd(f"edges = {len(edges[candidate])}, unused = {candidate not in positions}")
                if len(edges[candidate]) == 3 and candidate not in positions:
                    next_node = candidate
                    break

        else:
            # correct node is unused shared neighbor of node to the left and node above
            for candidate in (edges[grid[y][x-1]] & edges[grid[y-1][x]]):
                printd(f"middle, bottom edge or right edge: candidate {candidate}")
                printd(f"unused = {candidate not in positions}")
                if candidate not in positions:
                    next_node = candidate
                    break

        if next_node == 0:
            print("error: failed to place node")
            exit()
        grid[y][x] = next_node
        positions[next_node] = (x, y)
        printd(f"placed {next_node} at ({x}, {y})")

printd(grid)

x1_ref = 47
y1_ref = 30
x2_ref = 29
y2_ref = 59
x3_ref = 56
y3_ref = 35

x1, y1 = positions[1]
x2, y2 = positions[2]
x3, y3 = positions[3]

dx1 = (x1 - x2) // (x1_ref - x2_ref)
dx2 = (x1 - x3) // (x1_ref - x3_ref)
dx3 = (x2 - x3) // (x2_ref - x3_ref)
dy1 = (y1 - y2) // (y1_ref - y2_ref)
dy2 = (y1 - y3) // (y1_ref - y3_ref)
dy3 = (y2 - y3) // (y2_ref - y3_ref)

if dx1 != dx2 or dx1 != dx3 or dy1 != dy2 or dy1 != dy3:
    print("error: failed to align grid")
    exit()

x2026, y2026 = positions[2026]
x_target = x1_ref + (x2026 - x1) * dx1
y_target = y1_ref + (y2026 - y1) * dy1
print(x_target, y_target)
