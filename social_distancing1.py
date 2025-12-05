#https://usaco.org/index.php?page=viewproblem2&cpid=1035
import statistics
# import sys

# sys.stdin = open("socdist1.in", "r")
# sys.stdout = open("socdist1.out", "w") 

n = int(input())

cows = [i for i in input()]

d = []
pos = [i for i in range(n) if cows[i] == "1"]
l = pos[0]
r = n - pos[-1] - 1

for i in range(len(pos) - 1):
    a = pos[i]
    b = pos[i + 1]
    d.append({"i1": a, "i2": b, "d": b - a})

sorted_d = sorted(d, key=lambda x:x["d"])
if len(sorted_d) == 1:
    
else:
    max_pos = sorted([int(statistics.mean([sorted_d[-2]["i1"], sorted_d[-2]["i2"]])), int(statistics.mean([sorted_d[-1]["i1"], sorted_d[-1]["i2"]])), l, r])

print(max_pos)
cows[max_pos[-1]] = "1"
cows[max_pos[-2]] = "1"

min_d = float('Inf')
pos = [i for i in range(n) if cows[i] == "1"]
for i in range(len(pos) - 1):
    a = pos[i]
    b = pos[i + 1]
    if b - a < min_d:
        min_d = b - a

print(min_d)