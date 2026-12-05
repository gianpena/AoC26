from aocinput import AOCInput, InputMode

for line in AOCInput(year=2026, day=5, mode=InputMode.REAL_INPUT).lines():
    pass

buttons = list(map(lambda s: s[1:-1], line.split()))

def set_bits(n):
    bits = []
    for i in range(len(buttons)):
        if n & (1 << i):
            bits.append(i)
    return bits

reachable = {0}

def dfs(j, n):
    reachable.add(n)
    if j >= 3: return

    for i in range(len(buttons)):

        n_ = n
        btn = buttons[i]
        if btn.isdigit():
            n_ *= 10
            n_ += int(btn)
        elif btn[0] == '*':
            n_ *= int(btn[1:])
        elif btn[0] == '/':
            n_ //= int(btn[1:])
        elif btn == 'oct':
            n_ = int(oct(n_)[2:])
        elif btn == 'bksp':
            n_ //= 10
        elif '->' in btn:
            n_ = str(n_)

            import re
            n_ = int(re.sub(btn[:1], btn[-1:], n_))

        dfs(j+1,n_)


dfs(0,0)

print(sum(reachable))
