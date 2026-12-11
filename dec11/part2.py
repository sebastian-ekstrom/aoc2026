import sys

debug = False
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

acc_ranges = [(2026, 2026)]
n = 0
for line in reversed(lines):
    print(f"line {len(lines) - n}: {len(acc_ranges)} ranges")
    n += 1
    if debug:
        print(acc_ranges)
        print(line)
        input()
    next_acc = []

    tokens = line.split()
    op_mod = tokens[3]

    for start, end in acc_ranges:
        if op_mod == "+":
            mod = int(tokens[4])
            start_mod = start - mod
            end_mod = end - mod
        elif op_mod == "-":
            mod = int(tokens[2])
            start_mod = mod - end
            end_mod = mod - start

        if len(tokens) > 5:
            op_cmp = tokens[7]
            cmp = int(tokens[8])

            if op_cmp == "<":
                if end_mod < cmp:
                    next_acc.append((start_mod, end_mod))
                elif start_mod < cmp:
                    next_acc.append((start_mod, cmp - 1))

                if start >= cmp:
                    next_acc.append((start, end))
                elif end >= cmp:
                    next_acc.append((cmp, end))

            elif op_cmp == ">":
                if start_mod > cmp:
                    next_acc.append((start_mod, end_mod))
                elif end_mod > cmp:
                    next_acc.append((cmp + 1, end_mod))

                if end <= cmp:
                    next_acc.append((start, end))
                elif start <= cmp:
                    next_acc.append((start, cmp))

        else:
            next_acc.append((start_mod, end_mod))

    acc_ranges = []
    printd(f"before merge: {sorted(next_acc)}")
    for start, end in sorted(next_acc):
        if len(acc_ranges) == 0:
            acc_ranges.append((start, end))
        else:
            prev_start, prev_end = acc_ranges[-1]
            if prev_end >= start - 1:
                acc_ranges[-1] = (prev_start, max(prev_end, end))
            else:
                acc_ranges.append((start, end))


print(sum([end + 1 - start for start, end in acc_ranges]))
