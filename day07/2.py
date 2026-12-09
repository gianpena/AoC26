from sympy import linsolve
from utils import generate

eqns, variables = generate()

S = list(linsolve(eqns,variables))[0]
for var, val in zip(variables, S):
    if str(var) not in ['X_x', 'X_y']: continue
    print(f"{var} = {val}")