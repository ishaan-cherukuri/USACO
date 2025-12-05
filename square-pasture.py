#http://www.usaco.org/index.php?page=viewproblem2&cpid=663

import sys

sys.stdin = open("square.in", "r")
sys.stdout = open("square.out", "w")

rec1 = [int(token) for token in input().split()]
rec2 = [int(token) for token in input().split()]
p2 = (rec1[2], rec1[3])
p1 = (rec2[0], rec2[1])

print((p2[1] - p1[0]) ** 2)