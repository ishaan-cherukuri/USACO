#https://usaco.org/index.php?page=viewproblem2&cpid=568
import sys

sys.stdin = open("speeding.in", "r")
sys.stdout = open("speeding.out", "w")

n, m = [int(token) for token in input().split()]

speed_limits = []

for i in range(n):
    seg, limit = [int(token) for token in input().split()]
    for j in range(seg):
        speed_limits.append(limit)


bessie_speed = []

for i in range(m):
    seg, limit = [int(token) for token in input().split()]
    for j in range(seg):
        bessie_speed.append(limit)

max_over_speed = 0
for i in range(100):
    over_speed = bessie_speed[i] - speed_limits[i]
    if over_speed > max_over_speed:
        max_over_speed = over_speed

print(max_over_speed)

