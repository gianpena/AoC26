from aocinput import AOCInput, InputMode

from collections import defaultdict, deque
G = defaultdict(set)

for line in AOCInput(year=2026, day=6, mode=InputMode.REAL_INPUT).lines():
    u,v = line.split('-')
    for v0 in v.split(','):
        G[u].add(v0)
        G[v0].add(u)

n = len(G)
rt = int(n**0.5)

def f(u):
    # u is assumed to be a corner of the square
    cost = {u: 0}

    dq = deque([(u,0)])
    while dq:
        u, total_cost = dq.popleft()
        for v in G[u]:
            if v in cost: continue
            cost[v] = cost[u]+1
            dq.append((v, cost[v]))

    ans = set([u for u,v in cost.items() if v == rt-1])
    return ans

corners = [u for u,v in G.items() if len(v) == 2]
U = set(map(str, range(1,n+1)))
for corner in corners:
    U &= f(corner)

print(U)