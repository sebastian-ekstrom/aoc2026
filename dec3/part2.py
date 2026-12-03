import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

h = len(lines)
w = len(lines[0])

trees = set()
for x in range(w):
    for y in range(h):
        if lines[y][x] == "#":
            trees.add((x, y))

squares = 0
for x, y in trees:
    for dx in range(1, w - x):
        for dy in range(h - y):
            if (x + dx, y + dy) in trees and (x - dy, y + dx) in trees and (x + dx - dy, y + dx + dy) in trees:
                squares += 1
print(squares)
