
with open("input.txt") as f:
    data = f.read().strip()

pattern = "roygbv"
ptr = 0
cntr = 0

for c in data:
    idx = pattern.index(c)
    delta = idx-ptr
    if delta <= 0:
        cntr += len(pattern)
    cntr += delta
    ptr = idx

print(cntr)

