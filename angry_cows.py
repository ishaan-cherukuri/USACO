n = int(input())

cows = [int(input()) for _ in range(n)]
cows.sort()
max_total = -1

for i in range(n):

    total = 1
    power = 1
    start = cows[i]

    while (start - power) > cows[0]:
        found = False
        
        for j in range(i - 1, -1, -1):
            if cows[j] >= (start - power):
                found = True
                start = cows[j]
                total += 1
        if not found:
            break
        power += 1

    power = 1
    start = cows[i]
    while (start + power) < cows[-1]:
        found = False

        for k in range(i + 1, n):
            if cows[k] <= (start + power):
                found = True
                start = cows[k]
                total += 1
        if not found:
            break
        power += 1

    max_total = max(total, max_total)
print(max_total)
