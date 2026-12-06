import sys
from collections import defaultdict
from math import sqrt

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)


def find_nodes_at_distance(node, edges, dist):
    visited_nodes = set()
    current_nodes = { node }
    for _ in range(dist):
        printd(current_nodes)
        visited_nodes |= current_nodes
        next_nodes = set()
        for current_node in current_nodes:
            for neighbor in edges[current_node]:
                if neighbor not in visited_nodes:
                    next_nodes.add(neighbor)
        current_nodes = next_nodes
    printd(current_nodes)
    return current_nodes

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
dist_to_middle = side
corners = []
for node, neighbors in edges.items():
    if len(neighbors) == 2:
        corners.append(node)
printd(corners, dist_to_middle)

potential_middles = find_nodes_at_distance(corners[0], edges, dist_to_middle)
for corner in corners[1:]:
    potential_middles &= find_nodes_at_distance(corner, edges, dist_to_middle)

printd(len(potential_middles))
print(potential_middles.pop())
