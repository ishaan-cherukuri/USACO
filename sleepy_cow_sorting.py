#https://usaco.org/index.php?page=viewproblem2&cpid=892
def find_break_index(nums):
    for i in range(len(nums) - 2, -1, -1):
        if nums[i] > nums[i + 1]:
            return i + 1
        
    return len(nums) - 1

import bisect
import sys

sys.stdin = open("sleepy.in", "r")
sys.stdout = open("sleepy.out", "w")

n = int(input())

nums = [int(token) for token in input().split()]

sorted_index = find_break_index(nums)

result = 0
while sorted_index != 0:
    target = nums[0]
    indice = bisect.bisect_left(nums[sorted_index::], target) + sorted_index - 1
    nums.remove(target)
    nums.insert(indice, target)
    sorted_index -= 1
    result += 1

print(result)