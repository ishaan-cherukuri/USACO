n = int(input())
arr = list(map(int, input().split()))

count = {}
min_index = {}

for i in range(n):
    num = arr[i]
    if num not in count:
        count[num] = 1
    else:
        count[num] += 1

    if num not in min_index:
        min_index[num] = []
    min_index[num].append(i)

for num in min_index:
    if count[num] >= 2:
        min_index[num] = min_index[num][-2]
    else:
        min_index[num] = -1

seensofar = []
seen = set()

for num in arr:
    if num not in seen:
        seen.add(num)
    seensofar.append(len(seen))


ans = 0

for i in range(1, n + 1):
    num = arr[i - 1]
    if count[num] >= 2 and i == min_index[num] + 1:
        ans += seensofar[i - 1] - 1
print(ans)
