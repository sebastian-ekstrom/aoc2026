import sys
from math import sqrt, ceil

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def get_char_at(pos, seed):
    l0 = len(seed)
    while pos > l0:
        printd(pos)
        # l_n = l0 + (n^2 + n) / 2 -> n = -1/2 +(/-) sqrt(2*l_n - 2*l0 + 1/4)
        # l_n: length after n steps, l0: seed length
        n = ceil(-0.5 + sqrt(2 * pos - 2 * l0 + 0.25))
        l_n = l0 + (n**2 + n) // 2
        printd(n, l_n, l0)
        pos = n + (l_n - pos)
    printd(pos)
    printd(seed[pos - 1])
    return(seed[pos - 1])


filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1]) + 100000000000000
# ~ start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

password = "".join(get_char_at(start + i, seed) for i in range(length))
print(password)
