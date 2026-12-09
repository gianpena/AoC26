from sympy import symbols
from aocinput import AOCInput, InputMode

def define(variables, lst):
    for u in lst:
        for c in 'xy':
            if f'{u}_{c}' not in variables:
                variables[f'{u}_{c}'] = symbols(f'{u}_{c}')

def generate():
    number = r'(?:-|\+)?[0-9]+'
    token = r'[a-zA-Z]+'

    variables = {}
    equations = []

    import re
    for line in AOCInput(year=2026, day=7, mode=InputMode.REAL_INPUT).lines():
        if m := re.fullmatch(f"({token}) is at ({number}),({number})", line):
            u,x,y = m.groups()
            x,y = int(x),int(y)
            define(variables, [u])

            equations.append(variables[f'{u}_x'] - x)
            equations.append(variables[f'{u}_y'] - y)
        elif m := re.fullmatch(f"({token}) is ({number}),({number}) from ({token})", line):
            u,dx,dy,v = m.groups()
            dx,dy = int(dx),int(dy)
            define(variables, [u,v])

            equations.append(variables[f'{u}_x'] - variables[f'{v}_x'] - dx)
            equations.append(variables[f'{u}_y'] - variables[f'{v}_y'] - dy)
        elif m := re.fullmatch(f"({token}) is between ({token}) and ({token})", line):
            w,u,v = m.groups()
            define(variables, [u,v,w])

            equations.append(2*variables[f'{w}_x'] - variables[f'{u}_x'] - variables[f'{v}_x'])
            equations.append(2*variables[f'{w}_y'] - variables[f'{u}_y'] - variables[f'{v}_y'])

    return equations, list(variables.values())