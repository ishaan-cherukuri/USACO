# https://usaco.org/index.php?page=viewproblem2&cpid=1133
import itertools

n, m = [int(token) for token in input().split()]
points = [(0, 1), (-1, 0), (0, -1), (1, 0)]

grid = []
for i in range(n):
    grid.append([token for token in input()])

total = 0
pairs_seen = set()

for h in range(n):
    for w in range(m):
        spot = grid[h][w]
        if spot == "G":
            result = []
            for dx, dy in points:
                x, y = h + dx, w + dy
                if 0 <= x < n and 0 <= y < m:
                    if grid[x][y] == "C":
                        result.append((x, y))

            if len(result) > 2:
                total += 1
            elif len(result) == 2:
                a = tuple(sorted((result[0], result[1])))
                if a not in pairs_seen:
                    pairs_seen.add(a)
                    total += 1
print(total)
