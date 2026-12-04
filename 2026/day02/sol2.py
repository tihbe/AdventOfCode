from collections import Counter

with open("input.txt") as f:
    data = f.read().strip()

counts = Counter(data)
pattern = "rvbgyo"

cntr = 0
skip = 0
for c in pattern:
    if counts[c] == 0:
        skip += 1
    else:
        cntr += 6 * counts[c] - skip
        skip = 1

print(cntr)
