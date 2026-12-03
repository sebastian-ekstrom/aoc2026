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
    for l in range(1, min(w - x, h - y)):
        if (x+l, y) in trees and (x, y+l) in trees and (x+l, y+l) in trees:
            squares += 1
print(squares)
