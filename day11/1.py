
acc = 2026

from aocinput import AOCInput, InputMode
import re
number = r'-?\d+'
condition = f'acc [<>] {number}'

for line in AOCInput(year=2026, day=11, mode=InputMode.REAL_INPUT).lines():
    if m := re.fullmatch(f'acc = acc \+ ({number})', line):
        n = int(m.group(1))
        acc += n
    elif m := re.fullmatch(f'acc = ({number}) - acc', line):
        n = int(m.group(1))
        acc = n - acc
    elif m := re.fullmatch(f'acc = acc \+ ({number}) if ({condition})', line):
        n, cond = m.groups()
        n = int(n)
        if eval(cond):
            acc += n
    elif m := re.fullmatch(f'acc = ({number}) - acc if ({condition})', line):
        n, cond = m.groups()
        n = int(n)
        if eval(cond):
            acc = n - acc

print(acc)