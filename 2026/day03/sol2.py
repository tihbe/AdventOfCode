import numpy as np
from itertools import combinations

mat = np.array([[*line.strip()] for line in open("input.txt").readlines()])

x, y = np.nonzero(mat == "#")
positions = set(zip(x, y))
cntr = 0

for p1, p2 in combinations(positions, 2):
    x1, y1 = p1
    x2, y2 = p2

    # vec from p1 to p2
    d1 = x2 - x1
    d2 = y2 - y1

    # compute p3, p4
    x3 = x1 + d2
    y3 = y1 - d1
    x4 = x2 + d2
    y4 = y2 - d1

    if (x3, y3) in positions and (x4, y4) in positions:
        cntr += 1

    # other possibility for p3, p4
    x3 = x1 - d2
    y3 = y1 + d1
    x4 = x2 - d2
    y4 = y2 + d1

    if (x3, y3) in positions and (x4, y4) in positions:
        cntr += 1

# each square counted 4 times
print(cntr // 4)
