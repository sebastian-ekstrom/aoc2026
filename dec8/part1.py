import sys

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

n = 1
while len(seed) < start + length:
    seed += seed[n-1:2*n-1][::-1]
    n += 1

print(seed[start - 1:start + length - 1])
