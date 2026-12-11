import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

acc = 2026
for line in lines:
    tokens = line.split()
    modify = True
    if len(tokens) > 5:
        op_cmp = tokens[7]
        cmp = int(tokens[8])
        if op_cmp == "<":
            modify = acc < cmp
        elif op_cmp == ">":
            modify = acc > cmp
    if modify:
        op_mod = tokens[3]
        if op_mod == "+":
            acc += int(tokens[4])
        elif op_mod == "-":
            acc = int(tokens[2]) - acc

print(acc)
