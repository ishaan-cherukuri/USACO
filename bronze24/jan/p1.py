def inverse(old1, old2, a, b, n):
    new1 = old1 - b
    new2 = old2 - a
    if 0 <= new1 < n and 0 <= new2 < n:
        return True
    return False


def solve(n, a, b, grid):
    g = []
    black = []
    first = set()
    total = 0

    for i in range(n):
        for j in range(n):
            if grid[i][j] == "G":
                g.append((i, j))
            elif grid[i][j] == "B":
                black.append((i, j))
    if a == 0 and b == 0:
        return len(black) + len(g)

    # Black
    for l, r in black:
        total += 1
        new1 = l - b
        new2 = r - a
        if not (0 <= new1 < n and 0 <= new2 < n):
            return -1
        elif grid[new1][new2] == "W":
            return -1
        elif grid[new1][new2] == "B":
            continue
        else:
            first.add((new1, new2))
    # print(first)
    # Green
    for l, r in g:
        new1 = l - b
        new2 = r - a

        if (l, r) in first:
            total += 1
            # print(l, r)
            continue

        elif not (0 <= new1 < n and 0 <= new2 < n):
            total += 1
            # print(l, r)
            first.add((l, r))
        elif grid[new1][new2] == "W":
            total += 1
            # print(l, r)
            first.add((l, r))
        elif grid[new1][new2] == "G" and (new1, new2) not in first:
            # print(l, r)
            first.add((l, r))
            total += 1

    return total


t = int(input())

for i in range(t):
    n, a, b = [int(token) for token in input().split()]

    grid = [list(input()) for i in range(n)]
    print(solve(n, a, b, grid))
