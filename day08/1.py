from aocinput import AOCInput, InputMode

lines = AOCInput(year=2026, day=8, mode=InputMode.REAL_INPUT).lines()
seed = next(lines)[6:]
start = int(next(lines)[16:])
length = int(next(lines)[17:])

n = 1
while len(seed) < start+length:
    seed = seed + seed[n-1:2*n-1][::-1]
    n += 1

print(seed[start-1:start+length-1])