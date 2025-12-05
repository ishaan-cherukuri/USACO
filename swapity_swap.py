# http://www.usaco.org/index.php?page=viewproblem2&cpid=1013

import sys

sys.stdin = open("swap.in", "r")
sys.stdout = open("swap.out", "w")


def swap_array(a, b):
    global nums
    a1, a2 = a
    b1, b2 = b
    nums[a1 - 1 : a2] = nums[a1 - 1 : a2][::-1]
    nums[b1 - 1 : b2] = nums[b1 - 1 : b2][::-1]


n, k = [int(token) for token in input().split()]

a = [int(token) for token in input().split()]
b = [int(token) for token in input().split()]
nums = list(range(1, n + 1))

for i in range(k):
    swap_array(a, b)

for num in nums:
    print(num)
