#https://usaco.org/index.php?page=viewproblem2&cpid=616

import sys

sys.stdin = open("cbarn.in", "r")
sys.stdout = open("cbarn.out", "w")

def sim(start, cows, n):
    total_dist = 0
    door_count = 0
    for i in range(start, start + n):
        total_dist += cows[i % n] * door_count
        door_count += 1
    return total_dist

n = int(input())

cows = [int(input()) for i in range(n)]

min_dist = float("inf")
for i in range(n):
    res = sim(i, cows, n)
    if res < min_dist:
        min_dist = res
print(min_dist)
    