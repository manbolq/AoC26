instructions = list(map(str.strip, open("input","r").readlines()))
variables = {t+"x" if t.upper()==t and t.isalpha() else "Xx" for ins in instructions for t in ins.split()}
variables = sorted(list(variables.union({t[:-1]+"y" for t in variables})))

eqs = []
rhs = []

for ins in instructions.copy():
    if "is at" in ins:
        eq = [0]*len(variables)
        eq[variables.index(ins.split()[0]+"x")] = 1
        eqs.append(eq)
        eq = [0]*len(variables)
        eq[variables.index(ins.split()[0]+"y")] = 1
        eqs.append(eq)
        x,y = tuple(map(int, ins.split()[-1].split(",")))
        rhs.append(x)
        rhs.append(y)
    if "from" in ins:
        dx, dy = tuple(map(int, ins.split()[2].split(",")))
        eq = [0]*len(variables)
        eq[variables.index(ins.split()[0]+"x")] = 1
        eq[variables.index(ins.split()[-1]+"x")] = -1
        eqs.append(eq)
        rhs.append(dx)

        eq = [0]*len(variables)
        eq[variables.index(ins.split()[0]+"y")] = 1
        eq[variables.index(ins.split()[-1]+"y")] = -1
        eqs.append(eq)
        rhs.append(dy)
    if "between" in ins:
        eq = [0]*len(variables)
        m, l, r = ins.split()[0], ins.split()[3], ins.split()[5]
        eq[variables.index(m+"x")] = 2
        eq[variables.index(l+"x")] = -1
        eq[variables.index(r+"x")] = -1
        eqs.append(eq)
        rhs.append(0)

        eq = [0]*len(variables)
        eq[variables.index(m+"y")] = 2
        eq[variables.index(l+"y")] = -1
        eq[variables.index(r+"y")] = -1
        eqs.append(eq)
        rhs.append(0)

import numpy as np
sols = np.linalg.pinv(np.array(eqs)) @ np.array(rhs)
print(round(sols[variables.index("Xx")]), round(sols[variables.index("Xy")]))
