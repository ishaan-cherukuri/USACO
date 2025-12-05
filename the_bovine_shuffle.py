#https://usaco.org/index.php?page=viewproblem2&cpid=760

import sys

sys.stdin = open("shuffle.in", "r")
sys.stdout = open("shuffle.out", "w")

n = int(input())

shuffle = [int(token) for token in input().split()]

cow_id = [int(token) for token in input().split()]

cows = list(range(n))

shuffles = []

for _ in range(3):
    nums = [0] * n
    for j in range(n):
        nums[shuffle[j] - 1] = cows[j]
    cows = nums.copy()
    shuffles.append(cows.copy())

cows_dict = {num : val for num, val in zip(shuffles[-1], cow_id)}
for i in range(n):
        print(cows_dict[i])

        

