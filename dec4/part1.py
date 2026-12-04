import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    codes = [line.strip() for line in file]

total = 0
for code in codes:
    for length in range(1, len(code) + 1):
        instructions = ["?"] * length
        found = True
        for i in range(len(code)):
            if code[i] == "?":
                continue
            if instructions[i % length] == "?":
                instructions[i % length] = code[i]
            elif instructions[i % length] != code[i]:
                found = False
                break
        if found:
            total += length
            break

print(total)
