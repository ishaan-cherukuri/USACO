# http://www.usaco.org/index.php?page=viewproblem2&cpid=1060

def average(nums):

    total = 0

    for num in nums:
        total += num

    if len(nums) == 0:
        return 0

    else:
        return total / len(nums)

N = int(input())
result = 0
flowers = [int(token) for token in input().split()]

for i in range(N):

    for j in range(i, N):

        average_flower_petals = average(flowers[i: j + 1])

        for k in range(i, j + 1):

            if flowers[k] == average_flower_petals:
                result += 1
                break
                
print(result)