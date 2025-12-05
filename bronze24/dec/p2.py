n, q = [int(token) for token in input().split()]

cows = {}

count = 0
for i in range(q):
    a, b, c = [int(token) for token in input().split()]
    pos1 = f"_{b}{c}"
    pos2 = f"{a}_{c}"
    pos3 = f"{a}{b}_"
    if (pos1) in cows:
        cows[pos1] += 1
        if cows[pos1] == n:
            count += 1

    if (pos1) not in cows:
        cows[pos1] = 1

    if (pos2) in cows:
        cows[pos2] += 1
        if cows[pos2] == n:
            count += 1

    if (pos2) not in cows:
        cows[pos2] = 1

    if (pos3) in cows:
        cows[pos3] += 1
        if cows[pos3] == n:
            count += 1
    if (pos3) not in cows:
        cows[pos3] = 1

    print(count)
