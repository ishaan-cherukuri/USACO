#http://www.usaco.org/index.php?page=viewproblem2&cpid=713

import sys

sys.stdin = open("cowqueue.in", "r")
sys.stdout = open("cowqueue.out", "w")

n = int(input())

cows_ = []
for i in range(n):
    x, y = input().split()
    x = int(x)
    y = int(y)
    cows_.append({"time": x, "milking": y})
cows = sorted(cows_, key=lambda x: x["time"])

position = cows[0]["time"]
for cow in cows:
    time = cow["time"]
    milking = cow["milking"]
    
    if time - position > 0:
        position += (time - position) + milking
    else:
        position += milking

print(position)