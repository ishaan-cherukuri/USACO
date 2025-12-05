# https://usaco.org/index.php?page=viewproblem2&cpid=785
import sys

sys.stdin = open("outofplace.in", "r")
sys.stdout = open("outofplace.out", "w")


n = int(input())
nums = [int(int(input())) for i in range(n)]
sorted_nums = sorted(nums)

dir = []
diffs = []
for i in range(n):
    if sorted_nums[i] > nums[i]:
        diffs.append(i)
        dir.append("R")

    elif sorted_nums[i] < nums[i]:
        diffs.append(i)
        dir.append("L")

if dir.count("R") == 1:
    unsorted_index = diffs[-1]
else:
    unsorted_index = diffs[0]


pos_needed = sorted_nums.index(nums[unsorted_index])
index = nums[unsorted_index]

if pos_needed < unsorted_index:
    a = set(nums[pos_needed:unsorted_index])
    if index in a:
        print(len(a) - 1)
    else:
        print(len(a))
if pos_needed > unsorted_index:
    a = set(nums[unsorted_index: pos_needed])
    if index in a:
        print(len(a) - 1)
    else:
        print(len(a))