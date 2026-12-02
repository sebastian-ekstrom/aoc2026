import sys
from collections import defaultdict

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    program = file.readline().strip()

waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

freqs = defaultdict(int)

for color in program:
    freqs[color] += 1

order = "rvbgyo"
new_program = ""
for color in order:
    new_program += color * freqs[color]

distance = 0
for i in range(len(new_program)):
    if i == 0:
        move = waypoints[new_program[i]]
    else:
        move = (waypoints[new_program[i]] - waypoints[new_program[i-1]]) % 6
    if move == 0:
        move = 6
    distance += move
print(distance)
