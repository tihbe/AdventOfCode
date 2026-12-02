from collections import Counter
from math import prod

with open("input.txt") as f:
    d = f.readlines()

counts = Counter(int(i.rstrip()) for i in d)
print(prod(e for e, _ in counts.most_common()[-3:]))

