import sys
from z3 import *

debug = True
def printd(*args, **kwargs):
    if debug:
        print(*args, **kwargs)

def get_variables(variables, name):
    name_x = name + "_x"
    name_y = name + "_y"
    if name_x not in variables:
        var_x = Real(name_x)
        var_y = Real(name_y)
        variables[name_x] = var_x
        variables[name_y] = var_y
    else:
        var_x = variables[name_x]
        var_y = variables[name_y]
    return (var_x, var_y)

filename = sys.argv[1]
with open(filename) as file:
    lines = [line.strip() for line in file]

variables = {}
s = Solver()

for input_line in lines:
    tokens = input_line.split()
    if "at" in tokens:
        point = tokens[0]
        var_x, var_y = get_variables(variables, point)
        x, y = tokens[-1].split(",")
        s.add(var_x == int(x), var_y == int(y))
    elif "from" in tokens:
        point_1 = tokens[0]
        point_2 = tokens[-1]
        var_x_1, var_y_1 = get_variables(variables, point_1)
        var_x_2, var_y_2 = get_variables(variables, point_2)
        dx, dy = tokens[2].split(",")
        s.add(var_x_1 == var_x_2 + int(dx), var_y_1 == var_y_2 + int(dy))
    elif "between" in tokens:
        point_2 = tokens[0]
        point_1 = tokens[-3]
        point_3 = tokens[-1]
        var_x_1, var_y_1 = get_variables(variables, point_1)
        var_x_2, var_y_2 = get_variables(variables, point_2)
        var_x_3, var_y_3 = get_variables(variables, point_3)
        s.add(var_x_2 * 2 == var_x_1 + var_x_3, var_y_2 * 2 == var_y_1 + var_y_3)
    else:
        print(f"error: unable to parse line: {line}")

print(s.check())
m = s.model()
print(m[variables["X_x"]], m[variables["X_y"]])
