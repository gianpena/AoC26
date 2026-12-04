from aocinput import AOCInput, InputMode

ans = 0
for barcode in AOCInput(year=2026, day=4, mode=InputMode.REAL_INPUT).lines():

    def f(l):
        p = barcode[:l]

        for i in range(len(p)):
            chars = set()
            for j in range(i, len(barcode), len(p)):
                chars.add(barcode[j])
            chars.discard('?')
            if len(chars) > 1: return False

        return True

    for l in range(1, len(barcode)+1):
        if f(l):
            ans += l
            break

print(ans)