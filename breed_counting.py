import sys

sys.stdin = open("bcount.in", "r")
sys.stdout = open("bcount.out", "w")

n, q = [int(token) for token in input().split()]
nums = [int(input()) for i in range(n)]


prefix = []
for i in range(n + 1):
    prefix.append({1: 0, 2: 0, 3: 0})

pre = [0] * (n + 1)

for i in range(1, n + 1):
    p = {k: v for k, v in prefix[i - 1].items()}
    p[nums[i - 1]] += 1
    prefix[i] = p
for _ in range(q):
    x, y = [int(token) for token in input().split()]
    a = list(prefix[x - 1].values())
    b = list(prefix[y].values())
    print(" ".join([str(b[i] - a[i]) for i in range(3)]))
