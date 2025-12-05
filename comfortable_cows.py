#https://usaco.org/index.php?page=viewproblem2&cpid=1108
n = int(input())
board = set()
points = [(-1, 0), (0, 1), (1, 0), (0, -1)]
used = set()
total = 0
for l in range(n):
    index = [int(token) for token in input().split()]
    board.add((index[0], index[1]))

    directions = set()
    h, w = index
    for dx, dy in points:
        x, y = h + dx, w + dy
        if 0 <= x < 1000 and 0 <= y < 1000:
            directions.add((x, y))

    for direction in directions:
        if direction in board:
