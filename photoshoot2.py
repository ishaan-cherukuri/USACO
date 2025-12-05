# https://usaco.org/index.php?page=viewproblem2&cpid=1204
n = int(input())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

index_map = {value: idx + 1 for idx, value in enumerate(b)}

cows = [index_map[num] for num in a]

total = 0
b = cows[0]
for i in range(1, n):
    if cows[i] < b:
        total += 1
    else:
        b = cows[i]
print(total)
