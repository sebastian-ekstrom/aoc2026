import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    program = file.readline().strip()

waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

distance = 0
for i in range(len(program)):
    if i == 0:
        move = waypoints[program[i]]
    else:
        move = (waypoints[program[i]] - waypoints[program[i-1]]) % 6
    if move == 0:
        move = 6
    distance += move
print(distance)
