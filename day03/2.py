from aocinput import AOCInput, InputMode

grid = []
for line in AOCInput(year=2026, day=3, mode=InputMode.REAL_INPUT).lines():
    grid.append(line)

m,n = len(grid),len(grid[0])
ans = 0
tried = set()
squares = set()

for r1 in range(m):
    for c1 in range(n):
        for r2 in range(m):
            for c2 in range(n):
                if grid[r1][c1] != '#' or grid[r2][c2] != '#':
                    continue
                if (r1,c1) == (r2,c2): continue
                if ((r1,c1),(r2,c2)) in tried or ((r2,c2),(r1,c1)) in tried:
                    continue

                tried.add(((r1,c1),(r2,c2)))
                tried.add(((r2,c2),(r1,c1)))

                r,c = r2,c2
                dr,dc = r2-r1,c2-c1
                cells = [(r1,c1)]
                while (r,c) != (r1,c1) and 0 <= r < m and 0 <= c < n and grid[r][c] == '#':
                    dc,dr = -dr, dc
                    cells.append((r,c))
                    r += dr; c += dc

                cells.sort()

                if (r,c) == (r1,c1):
                    squares.add(tuple(cells))

print(len(squares))