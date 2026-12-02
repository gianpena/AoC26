from aocinput import AOCInput, InputMode

d = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

instructions = ''
for line in AOCInput(year=2026, day=2, mode=InputMode.REAL_INPUT).lines():
    instructions = line.strip()

pos = 0
ans = 0
for i in range(len(instructions)):
    n = d[instructions[i]]
    ans += 6+n-pos if n<=pos else n-pos
    pos = n

print(ans)
