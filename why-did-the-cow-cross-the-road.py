# http://www.usaco.org/index.php?page=viewproblem2&cpid=711

import sys

sys.stdin = open("crossroad.in", "r")
sys.stdout = open("crossroad.out", "w")

n = int(input())

cows = {}
total = 0
for i in range(n):
    id, status = [int(token) for token in input().split()]

    if id not in cows:
        cows[id] = status

    else:
        if cows[id] != status:
            total += 1
            cows[id] = status

print(total)