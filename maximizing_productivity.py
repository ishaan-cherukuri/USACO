#https://usaco.org/index.php?page=viewproblem2&cpid=1397

import bisect

n, q = [int(token) for token in input().split()]

closing_times = [int(token) for token in input().split()]
ti = [int(token) for token in input().split()]

delta = [c - t for c, t in zip(closing_times, ti)]

sorted_deltas = sorted(delta)

for i in range(q):
    v, s = [int(token) for token in input().split()]
    i = bisect.bisect_right(sorted_deltas, s)
    
    if n - i >= v:
        print("YES")
    else:
        print("NO")
