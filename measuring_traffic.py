# https://usaco.org/index.php?page=viewproblem2&cpid=917
import sys

sys.stdin = open("traffic.in", "r")
sys.stdout = open("traffic.out", "w")

n = int(input())

road = []
for i in range(n):
    a, b, c = [token for token in input().split()]
    road.append({"seg": a, "lower": int(b), "upper": int(c)})


lower, upper = float("-inf"), float("inf")

for i in range(n - 1, -1, -1):
    res = road[i]
    seg = res["seg"]
    a = res["lower"]
    b = res["upper"]

    if seg == "none":
        lower = max(lower, a)
        upper = min(upper, b)

    elif seg == "off":
        lower += a
        upper += b
    else:
        lower -= b
        upper -= a

        lower = max(0, lower)
print(" ".join([str(lower), str(upper)]))


lower, upper = float("-inf"), float("inf")

for i in range(n):
    res = road[i]
    seg = res["seg"]
    a = res["lower"]
    b = res["upper"]

    if seg == "none":
        lower = max(lower, a)
        upper = min(upper, b)

    elif seg == "on":
        lower += a
        upper += b
    else:
        lower -= b
        upper -= a

        lower = max(0, lower)
print(" ".join([str(lower), str(upper)]))
