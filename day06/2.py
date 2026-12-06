from aocinput import AOCInput, InputMode

from collections import defaultdict, deque
G = defaultdict(set)

for line in AOCInput(year=2026, day=6, mode=InputMode.REAL_INPUT).lines():
    u,v = line.split('-')
    for v0 in v.split(','):
        G[u].add(v0)
        G[v0].add(u)

def path(u, v):
    p = {u: u}
    dq = deque([u])
    while dq:
        x = dq.popleft()
        for y in G[x]:
            if y in p: continue
            p[y] = x
            dq.append(y)

    ans = []
    while p[v] != v:
        v = p[v]
        ans.append(v)
    return ans[::-1][1:]

corners = [u for u,v in G.items() if len(v) == 2]

# this assignment is arbitrary
# except for making sure opposite corners
# actually end up opposite to each other
# in your cartesian pseudo-plane
#
# in my input graph 300,1216 and 491,154 were the opposite corners
# you can see in my assignments here these pairs have manhattan distance 80
# indicating they are opposite corners
coords = {
    (0,0): '300',
    (40,0): '491',
    (0,40): '154',
    (40,40): '1216'
}

# fill the grid based on previous assignment
x = 1
for p in path('300', '491'):
    coords[x,0] = p
    x += 1

x = 1
for p in path('154', '1216'):
    coords[x,40] = p
    x += 1

y = 1
for p in path('300', '154'):
    coords[0,y] = p
    y += 1

y = 1
for p in path('491', '1216'):
    coords[40,y] = p
    y += 1

for x in range(1,40):
    y = 1
    for p in path(coords[x,0], coords[x,40]):
        coords[x,y] = p
        y += 1

# for this part i just plotted stuff out on desmos
# and reflected/rotated/translated until everything lined up
coords_ = {y:x for x,y in coords.items()}

def rotate(x,y):
    # rotate 90 degrees counterclockwise about 20,20
    return 20-(y-20), 20+(x-20)

def reflect(x,y):
    # reflects x,y about x=20
    return 40-x,y

coords_ = {x: rotate(*y) for x,y in coords_.items()}
coords_ = {x: (y[0]+20, y[1]+26) for x,y in coords_.items()}

print(coords_['2026'])