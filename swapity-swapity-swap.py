#http://www.usaco.org/index.php?page=viewproblem2&cpid=1014

import sys

sys.stdin = open("swap.in", "r")
sys.stdout = open("swap.out", "w")

n, k = [int(token) for token in input().split()]
nums = list(range(1, n + 1))
prev_swap = []

for i in range(2):
    l, r = [int(token) for token in input().split()]
    prev_swap.append([l, r])
    
if (k - 1) % 4 == 0:
    for i in range(1):
        a1, a2 = prev_swap[0]
        b1, b2 = prev_swap[1]
        nums = nums[:a1 - 1] + nums[a1 - 1:a2][::-1] + nums[a2::]
        nums = nums[:b1 - 1] + nums[b1 - 1:b2][::-1] + nums[b2::]
elif (k - 2) % 4 == 0:
    for i in range(2):
        a1, a2 = prev_swap[0]
        b1, b2 = prev_swap[1]
        nums = nums[:a1 - 1] + nums[a1 - 1:a2][::-1] + nums[a2::]
        nums = nums[:b1 - 1] + nums[b1 - 1:b2][::-1] + nums[b2::]
elif k % 3 == 0:
    for i in range(3):
        a1, a2 = prev_swap[0]
        b1, b2 = prev_swap[1]
        nums = nums[:a1 - 1] + nums[a1 - 1:a2][::-1] + nums[a2::]
        nums = nums[:b1 - 1] + nums[b1 - 1:b2][::-1] + nums[b2::]
elif k % 4 == 0:
    for i in range(4):
        a1, a2 = prev_swap[0]
        b1, b2 = prev_swap[1]
        nums = nums[:a1 - 1] + nums[a1 - 1:a2][::-1] + nums[a2::]
        nums = nums[:b1 - 1] + nums[b1 - 1:b2][::-1] + nums[b2::]

        
for num in nums:
    print(num)