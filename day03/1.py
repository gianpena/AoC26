from aocinput import AOCInput, InputMode

grid = []
for line in AOCInput(year=2026, day=3, mode=InputMode.REAL_INPUT).lines():
    grid.append(line)

m,n = len(grid),len(grid[0])
ans = 0
for r1 in range(m):
    for c1 in range(n):
        for r2 in range(r1+1,m):
            for c2 in range(c1+1,n):
                if grid[r1][c1] != '#' or grid[r2][c2] != '#':
                    continue

                if r2-r1 != c2-c1: continue
                ans += grid[r2][c1] == '#' and grid[r1][c2] == '#'

print(ans)