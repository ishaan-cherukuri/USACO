# http://www.usaco.org/index.php?page=viewproblem2&cpid=567
import sys

sys.stdin = open("paint.in", "r")
sys.stdout = open("paint.out", "w")

a, b = [int(token) for token in input().split()]
c, d = [int(token) for token in input().split()]

start = min(a, c)
end = max(b, d)

if c <= b and a <= d:
    print(end - start)
else:
    print((b - a) + (d - c))
