# https://usaco.org/index.php?page=viewproblem2&cpid=735

import sys

sys.stdin = open("lostcow.in", "r")
sys.stdout = open("lostcow.out", "w")

x, y = [int(token) for token in input().split()]

total_dist = 0
step = 1
curr_pos = x

if x > y:
    while curr_pos > y:
        curr_pos = x + step
        total_dist += abs(step) * 2
        step *= -2

elif x < y:
   while curr_pos < y:
        curr_pos = x + step
        total_dist += abs(step) * 2
        step *= -2

print(total_dist - abs(step) + abs(x - y))

    