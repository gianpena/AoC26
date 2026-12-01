from aocinput import AOCInput

from collections import Counter
c = Counter()

for line in AOCInput(2026, 1, True).lines():
    n = int(line)
    c[n] += 1

s = list((k,v) for k,v in c.items())
s.sort(key=lambda x: x[1], reverse=True)

ans = 1
for k,v in s[:3]:
    ans *= k

print(ans)