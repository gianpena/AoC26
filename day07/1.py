from aocinput import AOCInput, InputMode
from collections import defaultdict

number = r'(?:-|\+)?[0-9]+'
token = r'[a-zA-Z]+'

G = defaultdict(list)
statements = defaultdict(list)
nodes = set()

import re
for line in AOCInput(year=2026, day=7, mode=InputMode.REAL_INPUT).lines():
    if m := re.fullmatch(f"({token}) is at ({number}),({number})", line):
        t,x,y = m.groups()
        nodes.add(t)
        statements[t].append(line)
    elif m := re.fullmatch(f"({token}) is ({number}),({number}) from ({token})", line):
        t1,x,y,t2 = m.groups()
        G[t2].append(t1)
        nodes.add(t1); nodes.add(t2)
        statements[t1].append(line)
    elif m := re.fullmatch(f"({token}) is between ({token}) and ({token})", line):
        t1,t2,t3 = m.groups()
        G[t2].append(t1)
        G[t3].append(t1)
        nodes.add(t1); nodes.add(t2); nodes.add(t3)
        statements[t1].append(line)

from functools import cache

@cache
def dp(u):
    if not statements[u]:
        return float('nan'), float('nan')

    for statement in statements[u]:
        if m := re.fullmatch(f"{u} is at ({number}),({number})", statement):
            x,y = m.groups()
            return int(x), int(y)
        if m := re.fullmatch(f"{u} is ({number}),({number}) from ({token})", statement):
            x,y,t = m.groups()
            t = dp(t)
            if t != (float('nan'), float('nan')):
                return t[0]+int(x),t[1]+int(y)
        if m := re.fullmatch(f"{u} is between ({token}) and ({token})", statement):
            t1,t2 = m.groups()
            t1 = dp(t1); t2 = dp(t2)
            if t1 != (float('nan'), float('nan')) and t2 != (float('nan'), float('nan')):
                return (t1[0]+t2[0])/2, (t1[1]+t2[1])/2

    return float('nan'), float('nan')

print(dp('SHOVEL'))