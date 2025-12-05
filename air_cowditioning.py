# https://usaco.org/index.php?page=viewproblem2&cpid=1156


n = int(input())
p = [int(token) for token in input().split()]
t = [int(token) for token in input().split()]

d = [p[i] - t[i] for i in range(n)]

ans = 0
while d:
    if d[-1] == 0:
        d.pop()
        continue
    positive = d[-1] > 0
    amtChange = 1
    while amtChange < len(d):
        if d[-1 - amtChange] == 0:
            break
        if (d[-1 - amtChange] > 0) != positive:
            break
        amtChange += 1
    ans += 1
    for i in range(amtChange):
        if d[-1 - i] > 0:
            d[-1 - i] -= 1
        else:
            d[-1 - i] += 1

print(ans)
