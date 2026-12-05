import sys

def execute_op(op, number):
    number_string = str(number)
    if op == "bksp":
        if len(number_string) == 1:
            return 0
        return int(number_string[:-1])
    elif op == "oct":
        return int(oct(number)[2:])
    elif "->" in op:
        return int(number_string.replace(op[0], op[-1]))
    elif "*" in op:
        return number * int(op[1:])
    elif "/" in op:
        return number // int(op[1:])
    else:
        return int(number_string + op)



debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

filename = sys.argv[1]
with open(filename) as file:
    ops = [token[1:-1] for token in file.readline().strip().split()]

current_numbers = { 0 }
visited_numbers = current_numbers
while True:
    next_numbers = set()
    for number in current_numbers:
        for op in ops:
            new_number = execute_op(op, number)
            if new_number < 10000 and new_number not in visited_numbers:
                next_numbers.add(new_number)
    if len(next_numbers) == 0:
        break
    current_numbers = next_numbers
    visited_numbers |= current_numbers

print(sum(visited_numbers))
