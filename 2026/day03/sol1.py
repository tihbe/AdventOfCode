import numpy as np
from itertools import combinations

mat = np.array([[*line.strip()] for line in open("input.txt").readlines()])

x, y = np.nonzero(mat == "#")
positions = set(zip(x, y))
cntr = 0

for p1, p2 in combinations(positions, 2):
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 or y1 == y2:
        continue  # not diagonal
    if abs(x2 - x1) != abs(y2 - y1):
        continue  # not square
    if (x1, y2) in positions and (x2, y1) in positions:
        cntr += 1

# Each square actually counted 2 times (1 per diag)
print(cntr // 2)
