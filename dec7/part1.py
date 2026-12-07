import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

coordinates = {}
prerequisites = {}
instructions = {}

for line in lines:
    tokens = line.split()
    location = tokens[0]
    if "at" in tokens:
        x, y = tokens[-1].split(",")
        coordinates[location] = (int(x), int(y))
        if location == "SHOVEL":
            print(tokens[-1])
            exit()
    elif "from" in tokens:
        prerequisites[location] = {tokens[-1]}
        instructions[location] = tokens
    elif "between" in tokens:
        prerequisites[location] = {tokens[-3], tokens[-1]}
        instructions[location] = tokens
    else:
        print(f"error: unable to parse line: {line}")

while True:
    instructions_left = {}
    new_location_found = False
    for location, tokens in instructions.items():
        prereqs_met = True
        for prereq in prerequisites[location]:
            if prereq not in coordinates:
                prereqs_met = False
        if not prereqs_met:
            instructions_left[location] = tokens
            continue

        if "from" in tokens:
            x0, y0 = coordinates[tokens[-1]]
            dx, dy = tokens[2].split(",")
            coordinates[location] = (x0 + int(dx), y0 + int(dy))
        elif "between" in tokens:
            x0, y0 = coordinates[tokens[-3]]
            x1, y1 = coordinates[tokens[-1]]
            coordinates[location] = ((x0 + x1) // 2, (y0 + y1) // 2)
        new_location_found = True
        if location == "SHOVEL":
            print(coordinates["SHOVEL"])
            exit()

    if not new_location_found:
        print("all possible locations determined, exiting")
        break
    if len(instructions_left) == 0:
        print("all locations determined, exiting")
        break

    instructions = instructions_left
