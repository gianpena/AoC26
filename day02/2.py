from aocinput import AOCInput, InputMode

d = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

orderings = [
    ['r', 'v', 'b', 'g', 'y', 'o'],
    ['o', 'r', 'v', 'b', 'g', 'y'],
    ['y', 'o', 'r', 'v', 'b', 'g'],
    ['g', 'y', 'o', 'r', 'v', 'b'],
    ['b', 'g', 'y', 'o', 'r', 'v'],
    ['v', 'b', 'g', 'y', 'o', 'r'],
]

instructions = ''
for line in AOCInput(year=2026, day=2, mode=InputMode.REAL_INPUT).lines():
    instructions = line.strip()

from collections import Counter
instructions = Counter(instructions)

pos = 0
ans = 0
while sum(instructions.values()) > 0:
    for i in orderings[pos]:
        if not instructions[i]: continue

        n = d[i]
        ans += 6 + n - pos if n <= pos else n - pos
        pos = n
        instructions[i] -= 1
        break

print(ans)
