import sys
from collections import defaultdict

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    ids = [int(line.strip()) for line in file]

id_freqs = defaultdict(int)
for i in ids:
    id_freqs[i] += 1

common_ids = sorted((v, k) for k, v in id_freqs.items())
print(common_ids[-1][1] * common_ids[-2][1] * common_ids[-3][1])
