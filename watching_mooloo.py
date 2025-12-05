# https://usaco.org/index.php?page=viewproblem2&cpid=1301

n, k = [int(token) for token in input().split()]
days = [int(x) for x in input().split()]
total = 0
for i in range(n):
    if i == 0:
        total += k + 1
    else:
        # Decide whether to extend a subscription, or end it and start a new one
        extendCost = days[i] - days[i - 1]
        newCost = k + 1
        total += min(extendCost, newCost)
print(total)
