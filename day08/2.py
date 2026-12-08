from aocinput import AOCInput, InputMode
import sys
sys.setrecursionlimit(10**8)

lines = AOCInput(year=2026, day=8, mode=InputMode.REAL_INPUT).lines()
seed = next(lines)[6:]
password_start = int(next(lines)[16:]) + 100000000000000
password_length = int(next(lines)[17:])

n=1
L = len(seed)
while L < password_start+password_length:
    L += n
    n += 1

n -= 1

# L = 100000012392321
# n = 14142136

from functools import cache
@cache
def simulate(start, length):
    global seed
    sd = seed

    n=1
    while len(sd) < start + length:
        sd = sd + sd[n-1:2*n-1][::-1]
        n += 1

    return sd


def f(l,r,reversed,n,L):
    if L-n < password_length:
        s = simulate(l, r-l+1)[l:r+1]
        if reversed: s = s[::-1]
        return s

    if r < L-n:
        return f(l,r,reversed,n-1,L-n)
    if l >= L-n:
        width = r-l
        start_adjusted_ = l-(L-n)
        end_adjusted_ = start_adjusted_ + width

        start_adjusted = n-1-end_adjusted_ + n-1
        end_adjusted = n-1-start_adjusted_ + n-1

        return f(start_adjusted,end_adjusted,not reversed,n-1,L-n)

    return f(l,L-n-1,reversed,n-1,L-n) + f(L-n,r,reversed,n,L) if not reversed else f(L-n,r,reversed,n,L) + f(l,L-n-1,reversed,n-1,L-n)

print(f(password_start-1, password_start-1+password_length-1, False, n, L))