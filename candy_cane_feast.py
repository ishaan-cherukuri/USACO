#https://usaco.org/index.php?page=viewproblem2&cpid=1347

n, m = [int(token) for token in input().split()]

cows = [int(token) for token in input().split()]
canes = [int(token) for token in input().split()]

for cane in canes:
    base_height = 0
    total_height = cane
    for i in range(n):
        cow = cows[i]

        if cow > base_height and cow < total_height:
            temp = base_height

            base_height = cow
            cow += (cow - temp)
            cows[i] = cow

        elif cow >= total_height:
            cow += (total_height - base_height)
            cows[i] = cow
            break

for cow in cows:
    print(cow)

