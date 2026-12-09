from aocinput import AOCInput, InputMode
from collections import deque
d = {(-1, 0), (1, 0), (0, 1), (0, -1)}
traces = {
    'F': {(0,1),(1,0)},
    '7': {(0,-1),(1,0)},
    'J': {(0,-1),(-1,0)},
    'L': {(0,1),(-1,0)},
    '|': {(1,0),(-1,0)},
    '-': {(0,-1),(0,1)}
}
bad = {
    'F': {(0,1),(1,0)},
    '7': {(0,-1),(1,0)},
    'J': {(0,-1),(-1,0)},
    'L': {(0,1),(-1,0)},
    '|': {(0,-1),(0,1)},
    '-': {(1,0),(-1,0)},
}

grid = []
for line in AOCInput(year=2026, day=9, mode=InputMode.REAL_INPUT).lines():
    grid.append([ch for ch in line])
n = len(grid)

def neg(t):
    return -t[0], -t[1]

def possible(r,c,trace):
    # must not be pointed at by something impossible
    for dr,dc in d:
        r_,c_ = r + dr, c + dc
        if not (0 <= r_ < n and 0 <= c_ < n): continue
        if grid[r_][c_] not in traces: continue
        if neg((dr,dc)) in traces[grid[r_][c_]] and neg((dr,dc)) in bad[trace]: return False

    return True






def possibilities(r,c):
    # r,c is assumed to be a damaged trace

    ans = set(traces.keys())
    for trace, config in traces.items():
        if not possible(r,c,trace):
            ans.discard(trace)
            continue

        for dr,dc in config:
            r_, c_ = r + dr, c + dc
            if not (0 <= r_ < n and 0 <= c_ < n):
                ans.discard(trace)
                break
            if grid[r_][c_] == '#':
                ans.discard(trace)
                break

            if grid[r_][c_] != '.':
                if (r,c) not in list(map(lambda v: (r_+v[0], c_+v[1]), traces[grid[r_][c_]])):
                    ans.discard(trace)
                    break

    return list(ans)

dq = deque()

for r in range(n):
    for c in range(n):
        if grid[r][c] != '.': continue
        dq.append((r,c))

while dq:
    r,c = dq.popleft()
    S = possibilities(r,c)
    if len(S) != 1: continue

    grid[r][c] = S[0]
    for dr,dc in d:
        r_,c_ = r + dr, c + dc
        if not (0 <= r_ < n and 0 <= c_ < n): continue
        if grid[r_][c_] != '.': continue
        dq.append((r_,c_))

values = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}



# for row in grid:
#     print(''.join(row))

ans = 0
for r in range(n):
    for c in range(n):
        ans += (1 + r + 1000*c) * values.get(grid[r][c], 0)
print(ans)