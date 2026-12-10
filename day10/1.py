from aocinput import AOCInput, InputMode

grid = []
directions = [(-1,0),(1,0),(0,-1),(0,1)]

def solve():
    from collections import deque
    m,n = len(grid), len(grid[0])
    ans = 0

    dq = deque()
    shelters = set()
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '@':
                dq.append((0,r,c))
                grid[r][c] = '#'
            if grid[r][c] == 'S': shelters.add((r,c))

    while dq:
        cost, r, c = dq.popleft()
        if (r,c) in shelters:
            ans += cost
            continue

        for dr, dc in directions:
            r_, c_ = r+dr, c+dc
            if not (0 <= r_ < m and 0 <= c_ < n): continue
            if grid[r_][c_] == '#': continue

            grid[r_][c_] = '#'
            dq.append((cost+1, r_, c_))

    return ans

ans = 1
for line in AOCInput(year=2026, day=10, mode=InputMode.REAL_INPUT).lines():
    if not line:
        ans *= solve()
        grid = []
    else:
        grid.append(list(line))

ans *= solve()
print(ans)